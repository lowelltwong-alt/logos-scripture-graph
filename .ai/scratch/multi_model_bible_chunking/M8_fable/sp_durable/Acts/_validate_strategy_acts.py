#!/usr/bin/env python3
"""Validate an Acts book strategy (book_strategy_Acts.md plus strategy_plan_Acts.json) against the staged inventories.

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

What it enforces:
  - FACE. verse_inventory.json must declare numbering_face "WEB" (assert, never infer), and the plan the same face.
  - ZONES. web_greek_offset_map.json must declare ref_offset_zero_throughout true, and every zone must have offset 0,
    a known kind and an Acts ref; a plan entry carrying mt_dual or greek_dual, or a line carrying an oshb:Acts. or
    mt:Acts. token, is a failure.
  - TILING. Parents and parts each tile the book's WEB verse set exactly, contiguous from the first verse to the
    last, every ref real; the inventory's per-chapter counts must equal that set's.
  - PARENT-SEAM STRADDLES. A part may contain a parent seam (Ezekiel's ruled invariant, 2026-09-08: ROWS never
    straddle a parent seam; a part is a work assignment). Every such seam must be DECLARED in the plan and DISCLOSED in
    the markdown as "internal parent seam A:B/C:D", C:D being the parent start. An undisclosed straddle is a failure.
  - SPANS IN THE TEXT. Every parent and part span appears in the markdown as "C:V-C:V".
  - TOKEN REFS. Every web:Acts.C.V, rp:Acts.C.V or sbl:Acts.C.V token names a verse its own witness prints
    (acts_lib.WEB_VERSES, RP_VERSES, SBL_VERSES).
  - SECTIONS. The markdown has headings for sections 1 to 11 (section 11 is the OW-19 lens record).
  - LENS (OW-19). count >= 2 with a stated reason; a third lens names one of the decorrelating kinds the readiness
    record lists.
  - COVERAGE. Every prepared scrutiny target (acts_start_readiness.v1.json), every for_fable_end_review item of
    acts_device_inventory.json and every distinct zone ref of web_greek_offset_map.json is addressed exactly once, verbatim,
    with a section that exists and a disposition.

It writes nothing. Usage:
  _validate_strategy_acts.py --md FILE --plan FILE
  _validate_strategy_acts.py --selftest
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INV = HERE / "verse_inventory.json"
DEV = HERE / "acts_device_inventory.json"
READY = HERE / "acts_start_readiness.v1.json"
OFFSET = HERE / "web_greek_offset_map.json"
SECTIONS = range(1, 12)
REF = re.compile(r"^(\d+):(\d+)$")
TOKEN = re.compile(r"\b(web|rp|sbl):Acts\.(\d+)\.(\d+)\b")
OFF_FACE = re.compile(r"\b(?:oshb|mt):Acts\.")
ZONE_KINDS = ("web_empty_marker", "absent_in_sbl", "rp_separate_file_only", "rp_alternate_file_differs",
              "sbl_renumbered")
ZONE_REF = re.compile(r"^Acts\.(\d+)\.(\d+)$")
DUAL_KEYS = ("mt_dual", "greek_dual")


def assert_zones(offset):
    """Return the zone list, or refuse: every ref offset zero, every zone offset 0 with a known kind and an Acts ref."""
    zones = offset.get("zones")
    bad = [z for z in zones or [] if z.get("offset") != 0 or z.get("kind") not in ZONE_KINDS
           or not ZONE_REF.match(str(z.get("ref")))]
    if offset.get("ref_offset_zero_throughout") is not True or not isinstance(zones, list) or bad:
        raise SystemExit("REFUSED: web_greek_offset_map.json does not declare ref_offset_zero_throughout with offset-0 "
                         "zones of the known kinds %s; this validator has no dual arms and must not run" % (ZONE_KINDS,))
    return zones


def load_inputs():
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


def check(md, plan, ctx):
    ch = ctx["chapters"]
    problems = []
    if ctx["face"] != "WEB":
        problems.append("verse_inventory declares face %r; this validator expects 'WEB'" % ctx["face"])
    if plan.get("face") != ctx["face"]:
        problems.append("plan face %r differs from the inventory face %r" % (plan.get("face"), ctx["face"]))
    total = sum(ch.values())
    if ctx["declared_total"] != total:
        problems.append("inventory total_verses %r differs from its chapter sum %d" % (ctx["declared_total"], total))
    order = sorted(ctx["web_verses"])          # a verse SET: Acts' chapter counts are not last verse numbers
    index = {cv: i for i, cv in enumerate(order)}
    per = {}
    for c, _ in order:
        per[c] = per.get(c, 0) + 1
    if per != ch:
        problems.append("inventory chapter counts differ from the WEB verse set in chapters %s"
                        % sorted(c for c in set(per) | set(ch) if per.get(c) != ch.get(c)))

    def parse(s):
        m = REF.match(str(s))
        cv = (int(m.group(1)), int(m.group(2))) if m else None
        return cv if cv in index else None

    lines = md.splitlines()
    tiled = {}
    for kind in ("parents", "parts"):
        spans, bad = [], []
        for e in plan.get(kind) or []:
            a, b = parse(e.get("start")), parse(e.get("end"))
            if a is None or b is None or index[a] > index[b]:
                bad.append("%s %s: span %r-%r is not a real forward span" % (kind, e.get("id"), e.get("start"),
                                                                            e.get("end")))
                continue
            spans.append((e, a, b))
        problems += bad
        if not spans:
            problems.append("%s: none given" % kind)
            continue
        if spans[0][1] != order[0] or spans[-1][2] != order[-1]:
            problems.append("%s: do not run from %d:%d to %d:%d" % ((kind,) + order[0] + order[-1]))
        for (e1, _, b1), (e2, a2, _) in zip(spans, spans[1:]):
            if index[a2] != index[b1] + 1:
                problems.append("%s: after %s (%d:%d) expected %d:%d, got %d:%d" % (
                    (kind, e1.get("id")) + b1 + (order[min(index[b1] + 1, len(order) - 1)]) + a2))
        n = sum(index[b] - index[a] + 1 for _, a, b in spans)
        if n != total:
            problems.append("%s: sum to %d verses, the inventory has %d" % (kind, n, total))
        for e, a, b in spans:
            label = "%d:%d-%d:%d" % (a + b)
            if e.get("verses") != index[b] - index[a] + 1:
                problems.append("%s %s: verses %r, measured %d" % (kind, e.get("id"), e.get("verses"),
                                                                    index[b] - index[a] + 1))
            if not any(label in ln for ln in lines):
                problems.append("%s %s: span %s not found in the markdown" % (kind, e.get("id"), label))
            for k in DUAL_KEYS:
                if k in e:
                    problems.append("%s %s: carries %s, but Acts' refs are offset zero throughout (no dual applies)"
                                    % (kind, e.get("id"), k))
        tiled[kind] = spans

    straddles = []
    if tiled.get("parents") and tiled.get("parts"):
        starts = [a for _, a, _ in tiled["parents"][1:]]
        for e, a, b in tiled["parts"]:
            found = ["%d:%d/%d:%d" % (order[index[p] - 1] + p) for p in starts if index[a] < index[p] <= index[b]]
            declared = list(e.get("internal_parent_seams") or [])
            if sorted(found) != sorted(declared):
                problems.append("part %s: internal parent seams declared %s, measured %s" % (e.get("id"), declared,
                                                                                            found))
            for s in found:
                ok = ("internal parent seam " + s) in md
                straddles.append({"part": e.get("id"), "seam": s, "disclosed": ok})
                if not ok:
                    problems.append("part %s: contains parent seam %s and the markdown does not disclose it as "
                                    "'internal parent seam %s'" % (e.get("id"), s, s))

    off_face = [i for i, ln in enumerate(lines, 1) if OFF_FACE.search(ln)]
    if off_face:
        problems.append("MT-face Acts tokens (oshb:/mt:) on lines %s; Acts' refs are offset zero on every face"
                        % off_face[:10])
    faces = {"web": ctx["web_verses"], "rp": ctx["rp_verses"], "sbl": ctx["sbl_verses"]}
    unreal = sorted({m.group(0) for m in TOKEN.finditer(md)
                     if (int(m.group(2)), int(m.group(3))) not in faces[m.group(1)]})
    if unreal:
        problems.append("token refs that name no verse of their witness: %s" % unreal[:10])

    heads = {int(m.group(1)) for m in re.finditer(r"^##+\s*§(\d+)\b", md, re.M)}
    problems += ["section §%d missing" % n for n in SECTIONS if n not in heads]

    lens = plan.get("lens") or {}
    cnt = lens.get("count")
    if not isinstance(cnt, int) or cnt < 2:
        problems.append("lens.count must be an integer >= 2 (OW-19 floor), got %r" % cnt)
    if len(str(lens.get("reason") or "").strip()) < 40:
        problems.append("lens.reason must state why this count (OW-19: an unrecorded reason is a close-gate problem)")
    if isinstance(cnt, int) and cnt >= 3 and lens.get("third_lens_kind") not in ctx["kinds"]:
        problems.append("a third lens counts only if decorrelated: third_lens_kind %r is not one of %s"
                        % (lens.get("third_lens_kind"), ctx["kinds"]))

    for key, want, field in (("scrutiny_targets", ctx["targets"], "target"),
                             ("device_review_items", ctx["items"], "item"),
                             ("zone_dispositions", ctx["zones"], "ref")):
        got = [str(x.get(field)) for x in plan.get(key) or []]
        missing = [w for w in want if got.count(w) != 1]
        extra = [g for g in got if g not in want]
        if missing:
            problems.append("%s: not addressed exactly once: %s" % (key, missing))
        if extra:
            problems.append("%s: entries that match no source %s verbatim: %s" % (key, field, extra))
        for x in plan.get(key) or []:
            m = re.fullmatch(r"§(\d+)", str(x.get("section")))
            if not m or int(m.group(1)) not in heads:
                problems.append("%s %r: section %r is not a heading of the markdown" % (key, x.get(field),
                                                                                     x.get("section")))
            if not str(x.get("disposition") or "").strip():
                problems.append("%s %r: no disposition" % (key, x.get(field)))

    return {"face": ctx["face"], "inventory_total": total,
            "parents": {"count": len(tiled.get("parents") or [])},
            "parts": {"count": len(tiled.get("parts") or [])},
            "parent_seam_straddles": straddles,
            "straddle_rule": "allowed when declared and disclosed; rows never straddle a parent seam",
            "off_face_token_lines": len(off_face), "unreal_token_refs": len(unreal),
            "lens": {"count": cnt, "third_lens_kind": lens.get("third_lens_kind")},
            "predecessor_mentions": len(re.findall(r"\b(?:Ezek|Dan\b|Daniel|1Cor|1 Corinthians|John\b|Romans\b|Rom\b)", md)),
            "problems": problems, "verdict": "GREEN" if not problems else "RED"}


def selftest():
    web = {(3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (4, 4), (5, 1), (5, 2), (5, 3)}   # 4:3 an interior empty marker
    ctx = {"face": "WEB", "declared_total": 9, "chapters": {3: 3, 4: 3, 5: 3},
           "web_verses": web, "rp_verses": web | {(4, 3)}, "sbl_verses": web - {(5, 3), (4, 2)},
           "targets": ["t1"], "kinds": ["CROSS_BOOK"], "items": ["i1"],
           "zones": ["Acts.4.2", "Acts.4.3", "Acts.5.3"]}
    head = "\n".join("## §%d s" % n for n in SECTIONS)
    md = head + ("\n| P1 | 3:1-4:2 | web:Acts.4.2 |\n| P2 | 4:4-5:3 | rp:Acts.4.4 |"
                 "\n| W1 | 3:1-5:3 | - |\ninternal parent seam 4:2/4:4\n")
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
        ("off_face_token", md + "oshb:Acts.4.1 alone\n", good, ctx, "MT-face Acts tokens"),
        ("unreal_token", md + "web:Acts.5.4\n", good, ctx, "token refs that name no verse"),
        ("web_on_empty_marker", md + "web:Acts.4.3\n", good, ctx, "token refs that name no verse"),
        ("sbl_on_absent_verse", md + "sbl:Acts.5.3\n", good, ctx, "token refs that name no verse"),
        ("sbl_on_renumbered_verse", md + "sbl:Acts.4.2\n", good, ctx, "token refs that name no verse"),
        ("rp_on_separate_file_verse_ok", md + "rp:Acts.4.3 rp:Acts.5.3 web:Acts.5.3 sbl:Acts.4.1\n", good, ctx,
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


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--md")
    ap.add_argument("--plan")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not (a.md and a.plan):
        ap.error("--md and --plan are required")
    md = Path(a.md).read_text(encoding="utf-8")
    plan = json.loads(Path(a.plan).read_text(encoding="utf-8"))
    out = check(md, plan, load_inputs())
    out = dict({"md": a.md, "plan": a.plan}, **out)
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0 if out["verdict"] == "GREEN" else 1


if __name__ == "__main__":
    sys.exit(main())
