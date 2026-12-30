#!/usr/bin/env python3
"""Validate a Luke book strategy (book_strategy_Luke.md plus strategy_plan_Luke.json) against the staged inventories.

Ported 2026-12-09 by Luke/p0_scripts/port_validator_luke.py from Rom/_validate_strategy_rom.py (sha256 c69a43474c8e,
MEASURED), itself from John's, BEFORE the strategy lane launched, so the author runs a check it cannot edit. Like those
validators, it reads parents and parts from the plan and re-sums them, independent of the author's arithmetic. What
changed, beyond the book tokens, and why:
  - THE ORDER IS A VERSE SET, NOT A COUNT. Romans' validator built the book order as range(1, count + 1) per chapter
    from verse_inventory.json. In Luke that order would hold 17:36 (an empty WEB marker no witness fills) and drop
    17:37. The order here is luke_lib.VERSES (SP/Luke/tools/luke_lib.py, imported read-only), and the inventory's
    per-chapter counts are checked against it. Acts' validator made the same change for its interior markers.
  - Luke's zones are Romans' two kinds, at Luke's refs. web_greek_offset_map.json (MEASURED at staging) declares
    identity_throughout false and ref_offset_zero_throughout true, with zones absent_in_sbl (SBLGNT prints no
    Luke.23.17, which WEB and RP print) and web_empty_marker (WEB's 17:36, inside chapter 17). Every zone has offset 0.
    The validator reads the zones from the map, never from this docstring.
  - The readiness record is SP/Luke/luke_start_readiness.v1.json; its numbering lists (absent_in_sbl and
    web_empty_marker) must equal the offset map's.
  - The token arm is unchanged in logic: a web:/rp:/sbl: token must name a verse of the WEB verse set (RP prints the
    same set in Luke), so web:Luke.17.36 is unreal on every face, and an sbl: token on 23:17 is unreal because SBLGNT
    does not print it. A bare Luke.C.V mention is not checked (a zone disposition may name Luke.17.36 in prose).
  - The selftest's synthetic chapter 5 carries an INTERIOR marker (5:4), with cases a count-built order would fail;
    predecessor_mentions also counts Romans.
What it enforces:
  - FACE. verse_inventory.json must declare numbering_face "WEB" (assert, never infer), and the plan the same face.
  - ZONES. web_greek_offset_map.json must declare ref_offset_zero_throughout true, and every zone must have offset 0,
    a known kind and a Luke ref; a plan entry carrying mt_dual or greek_dual, or a line carrying an oshb:Luke. or
    mt:Luke. token, is a failure.
  - TILING. Parents and parts each tile the book exactly, contiguous from the first verse to the last, every ref real.
  - PARENT-SEAM STRADDLES. A part may contain a parent seam (Ezekiel's ruled invariant, 2026-09-08: ROWS never
    straddle a parent seam; a part is a work assignment). Every such seam must be DECLARED in the plan and DISCLOSED in
    the markdown as "internal parent seam A:B/C:D", C:D being the parent start. An undisclosed straddle is a failure.
  - SPANS IN THE TEXT. Every parent and part span appears in the markdown as "C:V-C:V".
  - TOKEN REFS. Every web:Luke.C.V or rp:Luke.C.V token names a verse of the inventory, and every sbl:Luke.C.V token
    names one that SBLGNT prints (not an absent_in_sbl zone).
  - SECTIONS. The markdown has headings for sections 1 to 11 (section 11 is the OW-19 lens record).
  - LENS (OW-19). count >= 2 with a stated reason; a third lens names one of the decorrelating kinds the readiness
    record lists.
  - COVERAGE. Every prepared scrutiny target (luke_start_readiness.v1.json), every for_fable_end_review item of
    luke_device_inventory.json and every zone ref of web_greek_offset_map.json is addressed exactly once, verbatim,
    with a section that exists and a disposition.

It writes nothing. Usage:
  _validate_strategy_luke.py --md FILE --plan FILE
  _validate_strategy_luke.py --selftest
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INV = HERE / "verse_inventory.json"
DEV = HERE / "luke_device_inventory.json"
READY = HERE / "luke_start_readiness.v1.json"
OFFSET = HERE / "web_greek_offset_map.json"
SECTIONS = range(1, 12)
REF = re.compile(r"^(\d+):(\d+)$")
TOKEN = re.compile(r"\b(web|rp|sbl):Luke\.(\d+)\.(\d+)\b")
OFF_FACE = re.compile(r"\b(?:oshb|mt):Luke\.")
ZONE_KINDS = ("absent_in_sbl", "web_empty_marker")
ZONE_REF = re.compile(r"^Luke\.(\d+)\.(\d+)$")
DUAL_KEYS = ("mt_dual", "greek_dual")


def _luke_lib():
    """luke_lib from SP/Luke/tools, imported read-only: its VERSES is the WEB verse set, and 17:36 is not in it."""
    sys.dont_write_bytecode = True
    if str(HERE / "tools") not in sys.path:
        sys.path.insert(0, str(HERE / "tools"))
    import luke_lib
    return luke_lib


def assert_zones(offset):
    """Return the zone list, or refuse: every ref offset zero, every zone offset 0 with a known kind and a Luke ref."""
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
    ready = json.loads(READY.read_text(encoding="utf-8"))["already_settled_for_luke"]
    zones = assert_zones(json.loads(OFFSET.read_text(encoding="utf-8")))
    absent = [z["ref"] for z in zones if z["kind"] == "absent_in_sbl"]
    empty = [z["ref"] for z in zones if z["kind"] == "web_empty_marker"]
    num = ready["numbering"]
    if num["absent_in_sbl"] != absent or num["web_empty_marker"] != empty:
        raise SystemExit("REFUSED: the readiness record's numbering lists differ from web_greek_offset_map.json")
    return {"zones": [z["ref"] for z in zones],
            "sbl_absent": {tuple(int(g) for g in ZONE_REF.match(r).groups()) for r in absent},
            "face": inv.get("numbering_face"), "declared_total": inv.get("total_verses"),
            "chapters": {int(k): int(v) for k, v in inv["chapters"].items()},
            "verses": sorted(_luke_lib().VERSES),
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
    # THE ORDER IS A VERSE SET, NOT A COUNT (G5): a chapter's count is not its last verse number when a WEB empty
    # marker sits inside it (Luke 17: 36 verses, last 37).
    order = sorted(ctx["verses"])
    per = {}
    for c, _v in order:
        per[c] = per.get(c, 0) + 1
    if per != ch:
        problems.append("inventory per-chapter counts differ from the WEB verse set's: %s"
                        % sorted((c, ch.get(c), per.get(c)) for c in set(ch) | set(per) if ch.get(c) != per.get(c))[:5])
    index = {cv: i for i, cv in enumerate(order)}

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
                    problems.append("%s %s: carries %s, but Luke's refs are offset zero throughout (no dual applies)"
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
        problems.append("MT-face Luke tokens (oshb:/mt:) on lines %s; Luke's refs are WEB = RP = SBLGNT (offset zero)"
                        % off_face[:10])
    unreal = sorted({m.group(0) for m in TOKEN.finditer(md)
                     if (int(m.group(2)), int(m.group(3))) not in index
                     or (m.group(1) == "sbl" and (int(m.group(2)), int(m.group(3))) in ctx["sbl_absent"])})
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
            "predecessor_mentions": len(re.findall(r"\b(?:Ezek|Dan\b|Daniel|1Cor|1 Corinthians|John\b|Romans|Rom\b)", md)),
            "problems": problems, "verdict": "GREEN" if not problems else "RED"}


def selftest():
    ctx = {"face": "WEB", "declared_total": 9, "chapters": {3: 3, 4: 3, 5: 3},
           "verses": [(3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (4, 3), (5, 1), (5, 2), (5, 4)],
           "targets": ["t1"], "kinds": ["CROSS_BOOK"], "items": ["i1"],
           "zones": ["Luke.4.1"], "sbl_absent": {(4, 1)}}
    head = "\n".join("## §%d s" % n for n in SECTIONS)
    md = head + ("\n| P1 | 3:1-4:2 | web:Luke.4.2 |\n| P2 | 4:3-5:4 | rp:Luke.4.3 |"
                 "\n| W1 | 3:1-5:4 | - |\ninternal parent seam 4:2/4:3\n")
    good = {"face": "WEB",
            "parents": [{"id": "P1", "start": "3:1", "end": "4:2", "verses": 5},
                        {"id": "P2", "start": "4:3", "end": "5:4", "verses": 4}],
            "parts": [{"id": "W1", "start": "3:1", "end": "5:4", "verses": 9, "internal_parent_seams": ["4:2/4:3"]}],
            "lens": {"count": 2, "reason": "x" * 40},
            "scrutiny_targets": [{"target": "t1", "section": "§7", "disposition": "d"}],
            "device_review_items": [{"item": "i1", "section": "§2", "disposition": "d"}],
            "zone_dispositions": [{"ref": "Luke.4.1", "section": "§3", "disposition": "d"}]}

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
        ("gap", md, mut(lambda p: p["parents"][1].update(start="5:1", verses=3)), ctx, "expected 4:3, got 5:1"),
        ("overlap", md, mut(lambda p: p["parents"][0].update(end="4:3", verses=6)), ctx, "sum to 10 verses"),
        ("undeclared_straddle", md, mut(lambda p: p["parts"][0].update(internal_parent_seams=[])), ctx,
         "internal parent seams declared []"),
        ("undisclosed_straddle", md.replace("internal parent seam 4:2/4:3", ""), good, ctx, "does not disclose"),
        ("span_absent", md.replace("| P2 | 4:3-5:4 |", "| P2 | - |"), good, ctx, "span 4:3-5:4 not found"),
        ("dual_on_offset_zero", md, mut(lambda p: p["parents"][0].update(mt_dual="oshb:Luke.3.1-oshb:Luke.4.2")),
         ctx, "carries mt_dual"),
        ("off_face_token", md + "oshb:Luke.4.1 alone\n", good, ctx, "MT-face Luke tokens"),
        ("unreal_token", md + "web:Luke.5.5\n", good, ctx, "token refs that name no verse"),
        ("sbl_on_absent_verse", md + "sbl:Luke.4.1\n", good, ctx, "token refs that name no verse"),
        ("web_on_empty_marker", md + "web:Luke.5.3 rp:Luke.5.3\n", good, ctx, "token refs that name no verse"),
        ("rp_and_web_on_absent_verse_ok", md + "rp:Luke.4.1 web:Luke.4.1 sbl:Luke.4.2\n", good, ctx, None),
        ("zone_missing", md, mut(lambda p: p.update(zone_dispositions=[])), ctx, "zone_dispositions: not addressed"),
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
        ("bad_ref", md, mut(lambda p: p["parts"][0].update(end="5:5")), ctx, "not a real forward span"),
        ("verses_wrong", md, mut(lambda p: p["parts"][0].update(verses=8)), ctx, "verses 8, measured 9"),
        ("count_built_end_refused", md, mut(lambda p: p["parts"][0].update(end="5:3")), ctx, "not a real forward span"),
        ("span_into_marker_refused", md, mut(lambda p: p["parents"][1].update(start="5:3")), ctx,
         "not a real forward span"),
        ("verse_after_marker_ok", md + "rp:Luke.5.4 web:Luke.5.4 sbl:Luke.5.4\n", good, ctx, None),
        ("inventory_counts_vs_verse_set", md, good, dict(ctx, chapters={3: 3, 4: 3, 5: 4}, declared_total=10),
         "per-chapter counts differ"),
    ]
    res = {}
    for name, m, p, c, want in cases:
        r = check(m, p, c)
        res[name] = (r["verdict"] == "GREEN") if want is None else any(want in x for x in r["problems"])
    z = {"ref": "Luke.23.17", "kind": "absent_in_sbl", "offset": 0}
    e = {"ref": "Luke.17.36", "kind": "web_empty_marker", "offset": 0}
    res["zones_ok_accepted"] = not refuses({"ref_offset_zero_throughout": True, "zones": [z]})
    res["offset_zero_false_refused"] = refuses({"ref_offset_zero_throughout": False, "zones": [z]})
    res["zone_offset_nonzero_refused"] = refuses({"ref_offset_zero_throughout": True, "zones": [dict(z, offset=1)]})
    res["zone_kind_unknown_refused"] = refuses({"ref_offset_zero_throughout": True, "zones": [dict(z, kind="x")]})
    res["zone_ref_foreign_refused"] = refuses({"ref_offset_zero_throughout": True, "zones": [dict(z, ref="Mark.5.4")]})
    res["zones_missing_refused"] = refuses({"ref_offset_zero_throughout": True})
    res["empty_marker_zone_accepted"] = not refuses({"ref_offset_zero_throughout": True, "zones": [z, e]})
    res["john_pericope_kind_refused"] = refuses({"ref_offset_zero_throughout": True,
                                                 "zones": [dict(z, kind="rp_alternate_file_differs")]})
    res["john_ref_refused"] = refuses({"ref_offset_zero_throughout": True, "zones": [dict(z, ref="John.5.4")]})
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
