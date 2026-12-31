"""Port Rom/_validate_strategy_rom.py to Acts/_validate_strategy_acts.py by count-asserted replacements (source digest
pinned), with three block replacements: the docstring's change list, load_inputs() and selftest(). The logic changes:
the tiling order is acts_lib's WEB verse set, never range(1, count + 1) (Acts' chapters 8, 15 and 24 have interior
empty markers, so a count is not a last verse); the inventory's per-chapter counts are checked against that set; the
token arm checks each prefix against its own witness's verse set; the zone arm takes all five Acts zone kinds and
dispositions each distinct zone ref once. Compiled and residual-scanned before writing; writes a new file only.
usage: python -B port_validator.py [--out FILE]   (default SP/Acts/_validate_strategy_acts.py)
"""
import argparse
import hashlib
import re
import sys
from pathlib import Path

SP = Path(__file__).resolve().parents[2]
SRC = SP / "Rom" / "_validate_strategy_rom.py"
PIN = None  # filled from the command line by the caller's measured digest; see below
ap = argparse.ArgumentParser()
ap.add_argument("--src-sha", required=True, help="the measured sha256 of Rom/_validate_strategy_rom.py")
ap.add_argument("--out", default=str(SP / "Acts" / "_validate_strategy_acts.py"))
a = ap.parse_args()
raw = SRC.read_bytes()
assert hashlib.sha256(raw).hexdigest() == a.src_sha, "source drifted from the given digest"
assert b"\r" not in raw
s = raw.decode("utf-8")

HEAD_NEW = '''"""Validate an Acts book strategy (book_strategy_Acts.md plus strategy_plan_Acts.json) against the staged inventories.

Ported 2026-12-09 from Rom/_validate_strategy_rom.py (itself from John's) by Acts/p0_scripts/port_validator.py. What
changed, beyond the book tokens:
  - Acts' zones are not Romans'. web_greek_offset_map.json (MEASURED at staging) declares identity_throughout false and
    ref_offset_zero_throughout true, with zones of five kinds: web_empty_marker (8:37, 15:34, 24:7), absent_in_sbl
    (24:7, 28:29), rp_separate_file_only (24:7), rp_alternate_file_differs (24:6, 24:8) and sbl_renumbered (19:41,
    whose words SBLGNT prints in its 19:40). Every zone has offset 0. The validator reads the zones from the map, never
    from this docstring.
  - THE ORDER IS A VERSE SET, NOT A COUNT. Romans' validator built the book order as range(1, count + 1) per chapter
    from verse_inventory.json. In Acts that order would hold 8:37, 15:34 and 24:7 (empty markers) and drop 8:40,
    15:41 and 24:27. The order here is acts_lib.WEB_VERSES, and the inventory's per-chapter counts are checked against
    it.
  - The readiness record is SP/Acts/acts_start_readiness.v1.json; its numbering.zones_by_kind must equal the map's.
  - The token arm checks each prefix against its own witness: web: against WEB_VERSES, rp: against RP_VERSES (which
    holds RP's separate-file 24:7), sbl: against SBL_VERSES (no 24:7, 28:29 or 19:41). A bare Acts.C.V mention is not
    checked, as in Romans (a zone disposition may name Acts.8.37 in prose).
  - The coverage arm dispositions each DISTINCT zone ref exactly once (24:7 is one ref in three zones);
    predecessor_mentions also counts Romans.

What it enforces:'''
head_old = s[s.index('"""Validate a Romans book strategy'):s.index("What it enforces:") + len("What it enforces:")]

LOAD_NEW = '''def load_inputs():
    inv = json.loads(INV.read_text(encoding="utf-8"))
    dev = json.loads(DEV.read_text(encoding="utf-8"))
    ready = json.loads(READY.read_text(encoding="utf-8"))["already_settled_for_acts"]
    zones = assert_zones(json.loads(OFFSET.read_text(encoding="utf-8")))
    by_kind = {}
    for z in zones:
        by_kind.setdefault(z["kind"], []).append(z["ref"])
    if ready["numbering"]["zones_by_kind"] != {k: sorted(v) for k, v in sorted(by_kind.items())}:
        raise SystemExit("REFUSED: the readiness record's zones differ from web_greek_offset_map.json")
    sys.path.insert(0, str(HERE / "tools"))
    import acts_lib  # noqa: E402  the explicit verse sets; never a count used as a last verse
    key = lambda r: tuple(int(g) for g in ZONE_REF.match(r).groups())  # noqa: E731
    return {"zones": ["Acts.%d.%d" % cv for cv in sorted({key(z["ref"]) for z in zones})],
            "web_verses": set(acts_lib.WEB_VERSES), "rp_verses": set(acts_lib.RP_VERSES),
            "sbl_verses": set(acts_lib.SBL_VERSES),
            "face": inv.get("numbering_face"), "declared_total": inv.get("total_verses"),
            "chapters": {int(k): int(v) for k, v in inv["chapters"].items()},
            "targets": list(ready["prepared_scrutiny_targets"]),
            "kinds": list(ready["lens_requirement_under_OW19"]["decorrelating_kinds"]),
            "items": [x["item"] for x in dev["for_fable_end_review"]]}


'''
load_old = s[s.index("def load_inputs():"):s.index("def check(md, plan, ctx):")]

ORDER_OLD = '''    order = [(c, v) for c in sorted(ch) for v in range(1, ch[c] + 1)]
    index = {cv: i for i, cv in enumerate(order)}
'''
ORDER_NEW = '''    order = sorted(ctx["web_verses"])          # a verse SET: Acts' chapter counts are not last verse numbers
    index = {cv: i for i, cv in enumerate(order)}
    per = {}
    for c, _ in order:
        per[c] = per.get(c, 0) + 1
    if per != ch:
        problems.append("inventory chapter counts differ from the WEB verse set in chapters %s"
                        % sorted(c for c in set(per) | set(ch) if per.get(c) != ch.get(c)))
'''
UNREAL_OLD = '''    unreal = sorted({m.group(0) for m in TOKEN.finditer(md)
                     if (int(m.group(2)), int(m.group(3))) not in index
                     or (m.group(1) == "sbl" and (int(m.group(2)), int(m.group(3))) in ctx["sbl_absent"])})
'''
UNREAL_NEW = '''    faces = {"web": ctx["web_verses"], "rp": ctx["rp_verses"], "sbl": ctx["sbl_verses"]}
    unreal = sorted({m.group(0) for m in TOKEN.finditer(md)
                     if (int(m.group(2)), int(m.group(3))) not in faces[m.group(1)]})
'''
SELFTEST_NEW = '''def selftest():
    web = {(3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (4, 4), (5, 1), (5, 2), (5, 3)}   # 4:3 an interior empty marker
    ctx = {"face": "WEB", "declared_total": 9, "chapters": {3: 3, 4: 3, 5: 3},
           "web_verses": web, "rp_verses": web | {(4, 3)}, "sbl_verses": web - {(5, 3), (4, 2)},
           "targets": ["t1"], "kinds": ["CROSS_BOOK"], "items": ["i1"],
           "zones": ["Acts.4.2", "Acts.4.3", "Acts.5.3"]}
    head = "\\n".join("## §%d s" % n for n in SECTIONS)
    md = head + ("\\n| P1 | 3:1-4:2 | web:Acts.4.2 |\\n| P2 | 4:4-5:3 | rp:Acts.4.4 |"
                 "\\n| W1 | 3:1-5:3 | - |\\ninternal parent seam 4:2/4:4\\n")
    good = {"face": "WEB",
            "parents": [{"id": "P1", "start": "3:1", "end": "4:2", "verses": 5},
                        {"id": "P2", "start": "4:4", "end": "5:3", "verses": 4}],
            "parts": [{"id": "W1", "start": "3:1", "end": "5:3", "verses": 9, "internal_parent_seams": ["4:2/4:4"]}],
            "lens": {"count": 2, "reason": "x" * 40},
            "scrutiny_targets": [{"target": "t1", "section": "§7", "disposition": "d"}],
            "device_review_items": [{"item": "i1", "section": "§2", "disposition": "d"}],
            "zone_dispositions": [{"ref": r, "section": "§3", "disposition": "d"} for r in ctx["zones"]]}

    def mut(f):
        p = json.loads(json.dumps(good))
        f(p)
        return p

    def refuses(offset):
        try:
            assert_zones(offset)
        except SystemExit:
            return True
        return False
    # each RED case names the problem it must raise, so a case cannot pass on some other failure
    cases = [
        ("green", md, good, ctx, None),
        ("gap", md, mut(lambda p: p["parents"][1].update(start="5:1", verses=3)), ctx, "expected 4:4, got 5:1"),
        ("overlap", md, mut(lambda p: p["parents"][0].update(end="4:4", verses=6)), ctx, "sum to 10 verses"),
        ("count_used_as_last_verse", md, mut(lambda p: p["parents"][0].update(end="4:3")), ctx,
         "not a real forward span"),
        ("inventory_counts_disagree", md, good, dict(ctx, chapters={3: 3, 4: 2, 5: 4}),
         "inventory chapter counts differ from the WEB verse set in chapters [4, 5]"),
        ("undeclared_straddle", md, mut(lambda p: p["parts"][0].update(internal_parent_seams=[])), ctx,
         "internal parent seams declared []"),
        ("undisclosed_straddle", md.replace("internal parent seam 4:2/4:4", ""), good, ctx, "does not disclose"),
        ("span_absent", md.replace("| P2 | 4:4-5:3 |", "| P2 | - |"), good, ctx, "span 4:4-5:3 not found"),
        ("dual_on_offset_zero", md, mut(lambda p: p["parents"][0].update(mt_dual="oshb:Acts.3.1-oshb:Acts.4.2")),
         ctx, "carries mt_dual"),
        ("off_face_token", md + "oshb:Acts.4.1 alone\\n", good, ctx, "MT-face Acts tokens"),
        ("unreal_token", md + "web:Acts.5.4\\n", good, ctx, "token refs that name no verse"),
        ("web_on_empty_marker", md + "web:Acts.4.3\\n", good, ctx, "token refs that name no verse"),
        ("sbl_on_absent_verse", md + "sbl:Acts.5.3\\n", good, ctx, "token refs that name no verse"),
        ("sbl_on_renumbered_verse", md + "sbl:Acts.4.2\\n", good, ctx, "token refs that name no verse"),
        ("rp_on_separate_file_verse_ok", md + "rp:Acts.4.3 rp:Acts.5.3 web:Acts.5.3 sbl:Acts.4.1\\n", good, ctx,
         None),
        ("zone_missing", md, mut(lambda p: p.update(zone_dispositions=p["zone_dispositions"][1:])), ctx,
         "zone_dispositions: not addressed"),
        ("zone_twice", md, mut(lambda p: p["zone_dispositions"].append(dict(p["zone_dispositions"][0]))), ctx,
         "zone_dispositions: not addressed"),
        ("section_missing", md.replace("## §11 s", ""), good, ctx, "section §11 missing"),
        ("lens_one", md, mut(lambda p: p["lens"].update(count=1)), ctx, "lens.count must be"),
        ("lens_no_reason", md, mut(lambda p: p["lens"].update(reason="short")), ctx, "lens.reason must"),
        ("lens_third_correlated", md, mut(lambda p: p["lens"].update(count=3, third_lens_kind="SAME_FAMILY")), ctx,
         "a third lens counts only"),
        ("target_missing", md, mut(lambda p: p.update(scrutiny_targets=[])), ctx, "scrutiny_targets: not addressed"),
        ("item_paraphrased", md, mut(lambda p: p["device_review_items"][0].update(item="I1")), ctx,
         "device_review_items: not addressed"),
        ("section_not_a_heading", md, mut(lambda p: p["scrutiny_targets"][0].update(section="§12")), ctx,
         "is not a heading"),
        ("no_disposition", md, mut(lambda p: p["device_review_items"][0].update(disposition="")), ctx,
         "no disposition"),
        ("plan_face_wrong", md, mut(lambda p: p.update(face="MT")), ctx, "plan face"),
        ("inventory_face_wrong", md, good, dict(ctx, face="MT"), "this validator expects 'WEB'"),
        ("bad_ref", md, mut(lambda p: p["parts"][0].update(end="5:4")), ctx, "not a real forward span"),
        ("verses_wrong", md, mut(lambda p: p["parts"][0].update(verses=8)), ctx, "verses 8, measured 9"),
    ]
    res = {}
    for name, m, p, c, want in cases:
        r = check(m, p, c)
        res[name] = (r["verdict"] == "GREEN") if want is None else any(want in x for x in r["problems"])
    zs = [{"ref": "Acts.8.37", "kind": "web_empty_marker", "offset": 0},
          {"ref": "Acts.28.29", "kind": "absent_in_sbl", "offset": 0},
          {"ref": "Acts.24.7", "kind": "rp_separate_file_only", "file": "ACT24.csv", "offset": 0},
          {"ref": "Acts.24.6", "kind": "rp_alternate_file_differs", "file": "ACT24.csv", "offset": 0},
          {"ref": "Acts.19.41", "kind": "sbl_renumbered", "sbl_ref": "Acts.19.40", "offset": 0}]
    z = zs[1]
    res["all_five_kinds_accepted"] = not refuses({"ref_offset_zero_throughout": True, "zones": zs})
    res["offset_zero_false_refused"] = refuses({"ref_offset_zero_throughout": False, "zones": [z]})
    res["zone_offset_nonzero_refused"] = refuses({"ref_offset_zero_throughout": True, "zones": [dict(z, offset=1)]})
    res["zone_kind_unknown_refused"] = refuses({"ref_offset_zero_throughout": True, "zones": [dict(z, kind="x")]})
    res["zone_ref_foreign_refused"] = refuses({"ref_offset_zero_throughout": True, "zones": [dict(z, ref="Mark.5.4")]})
    res["zones_missing_refused"] = refuses({"ref_offset_zero_throughout": True})
    res["romans_ref_refused"] = refuses({"ref_offset_zero_throughout": True, "zones": [dict(z, ref="Rom.14.24")]})
    print(json.dumps({"selftest": res, "passed": sum(res.values()), "of": len(res)}, indent=1))
    return 0 if all(res.values()) else 1


'''
selftest_old = s[s.index("def selftest():"):s.index("def main():")]
R = [
    (head_old, HEAD_NEW, 1),
    ("a known kind and a Rom ref; a plan entry carrying mt_dual or greek_dual, or a line carrying an oshb:Rom. or\n"
     "    mt:Rom. token, is a failure.",
     "a known kind and an Acts ref; a plan entry carrying mt_dual or greek_dual, or a line carrying an oshb:Acts. or\n"
     "    mt:Acts. token, is a failure.", 1),
    ("  - TILING. Parents and parts each tile the book exactly, contiguous from the first verse to the last, every ref real.",
     "  - TILING. Parents and parts each tile the book's WEB verse set exactly, contiguous from the first verse to the\n"
     "    last, every ref real; the inventory's per-chapter counts must equal that set's.", 1),
    ("  - TOKEN REFS. Every web:Rom.C.V or rp:Rom.C.V token names a verse of the inventory, and every sbl:Rom.C.V token\n"
     "    names one that SBLGNT prints (not an absent_in_sbl zone).",
     "  - TOKEN REFS. Every web:Acts.C.V, rp:Acts.C.V or sbl:Acts.C.V token names a verse its own witness prints\n"
     "    (acts_lib.WEB_VERSES, RP_VERSES, SBL_VERSES).", 1),
    ("rom_start_readiness.v1.json), every for_fable_end_review item of\n    rom_device_inventory.json and every zone ref",
     "acts_start_readiness.v1.json), every for_fable_end_review item of\n    acts_device_inventory.json and every distinct zone ref", 1),
    ("  _validate_strategy_rom.py --md FILE --plan FILE\n  _validate_strategy_rom.py --selftest",
     "  _validate_strategy_acts.py --md FILE --plan FILE\n  _validate_strategy_acts.py --selftest", 1),
    ('DEV = HERE / "rom_device_inventory.json"', 'DEV = HERE / "acts_device_inventory.json"', 1),
    ('READY = HERE / "rom_start_readiness.v1.json"', 'READY = HERE / "acts_start_readiness.v1.json"', 1),
    (r'TOKEN = re.compile(r"\b(web|rp|sbl):Rom\.(\d+)\.(\d+)\b")', r'TOKEN = re.compile(r"\b(web|rp|sbl):Acts\.(\d+)\.(\d+)\b")', 1),
    (r'OFF_FACE = re.compile(r"\b(?:oshb|mt):Rom\.")', r'OFF_FACE = re.compile(r"\b(?:oshb|mt):Acts\.")', 1),
    ('ZONE_KINDS = ("absent_in_sbl", "web_empty_marker")',
     'ZONE_KINDS = ("web_empty_marker", "absent_in_sbl", "rp_separate_file_only", "rp_alternate_file_differs",\n'
     '              "sbl_renumbered")', 1),
    (r'ZONE_REF = re.compile(r"^Rom\.(\d+)\.(\d+)$")', r'ZONE_REF = re.compile(r"^Acts\.(\d+)\.(\d+)$")', 1),
    ("known kind and a Rom ref.", "known kind and an Acts ref.", 1),
    (load_old, LOAD_NEW, 1),
    (ORDER_OLD, ORDER_NEW, 1),
    ("but Romans' refs are offset zero throughout (no dual applies)", "but Acts' refs are offset zero throughout (no dual applies)", 1),
    ('"MT-face Rom tokens (oshb:/mt:) on lines %s; Romans\' refs are WEB = RP = SBLGNT (offset zero)"',
     '"MT-face Acts tokens (oshb:/mt:) on lines %s; Acts\' refs are offset zero on every face"', 1),
    (UNREAL_OLD, UNREAL_NEW, 1),
    (r'r"\b(?:Ezek|Dan\b|Daniel|1Cor|1 Corinthians|John\b)"', r'r"\b(?:Ezek|Dan\b|Daniel|1Cor|1 Corinthians|John\b|Romans\b|Rom\b)"', 1),
    (selftest_old, SELFTEST_NEW, 1),
]
for old, new, n in R:
    c = s.count(old)
    assert c == n, (old[:80], c, n)
    s = s.replace(old, new)
left = [ln.strip()[:120] for ln in s.splitlines()
        if re.search(r"\bRom\b|\brom_|Romans", ln) and not re.search(
            r"Ported 2026-12-09 from Rom/|Acts' zones are not Romans'|Romans' validator built|as in Romans|"
            r"also counts Romans|Romans\\b\|Rom\\b|romans_ref_refused|Rom\.14\.24", ln)]
if left:
    sys.exit("RESIDUAL: %r" % left)
compile(s, "_validate_strategy_acts.py", "exec")
out = Path(a.out).resolve()
assert not out.exists(), "create-only: %s exists" % out
out.write_bytes(s.encode("utf-8"))
print(out.name, hashlib.sha256(s.encode("utf-8")).hexdigest())
