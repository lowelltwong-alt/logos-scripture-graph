#!/usr/bin/env python3
"""Validate a Hebrews book strategy (book_strategy_Heb.md plus strategy_plan_Heb.json) against the staged inventories.

Generated 2026-12-09 by Heb/p0_scripts/gen_validator_heb.py from Rom/_validate_strategy_rom.py (sha256 c69a43474c8e,
MEASURED; itself from John's), BEFORE the Hebrews strategy exists. What changed, beyond the book tokens:
  - Hebrews has no zone. web_greek_offset_map.json (MEASURED at staging) declares identity_throughout true,
    ref_offset_zero_throughout true and zones []: WEB, RP and SBLGNT print the same 303 verses in 13 chapters. The
    validator asserts all three and refuses to run otherwise; Romans' zone kinds (absent_in_sbl, web_empty_marker) are
    refused, not dispositioned.
  - The coverage arm's zone list is replaced by the ALLOCATION SEAMS the device inventory measured (lane D, gap G3):
    places where RP and SBLGNT allocate the same words to different sides of a verse seam. The MEASURED 1:1/1:2 seam
    must be among them, and every listed seam is addressed exactly once in plan.seam_dispositions.
  - The readiness record is SP/Heb/heb_start_readiness.v1.json; its numbering block must state the same identity.
  - predecessor_mentions also counts Romans.

What it enforces:
  - FACE. verse_inventory.json must declare numbering_face "WEB" (assert, never infer), and the plan the same face.
  - IDENTITY. web_greek_offset_map.json and the readiness record both declare identity with zero zones; a plan entry
    carrying mt_dual or greek_dual, or a line carrying an oshb:Heb. or mt:Heb. token, is a failure.
  - TILING. Parents and parts each tile the book exactly, contiguous from the first verse to the last, every ref real.
  - PARENT-SEAM STRADDLES. A part may contain a parent seam (Ezekiel's ruled invariant, 2026-09-08: ROWS never
    straddle a parent seam; a part is a work assignment). Every such seam must be DECLARED in the plan and DISCLOSED in
    the markdown as "internal parent seam A:B/C:D", C:D being the parent start. An undisclosed straddle is a failure.
  - SPANS IN THE TEXT. Every parent and part span appears in the markdown as "C:V-C:V".
  - TOKEN REFS. Every web:Heb.C.V, rp:Heb.C.V or sbl:Heb.C.V token names a verse of the inventory.
  - SECTIONS. The markdown has headings for sections 1 to 11 (section 11 is the OW-19 lens record).
  - LENS (OW-19). count >= 2 with a stated reason; a third lens names one of the decorrelating kinds the readiness
    record lists.
  - COVERAGE. Every prepared scrutiny target (heb_start_readiness.v1.json), every for_fable_end_review item of
    heb_device_inventory.json and every allocation seam of heb_device_inventory.json is addressed exactly once,
    verbatim, with a section that exists and a disposition.

It writes nothing. Usage:
  _validate_strategy_heb.py --md FILE --plan FILE
  _validate_strategy_heb.py --selftest
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
INV = HERE / "verse_inventory.json"
DEV = HERE / "heb_device_inventory.json"
READY = HERE / "heb_start_readiness.v1.json"
OFFSET = HERE / "web_greek_offset_map.json"
SECTIONS = range(1, 12)
REF = re.compile(r"^(\d+):(\d+)$")
TOKEN = re.compile(r"\b(web|rp|sbl):Heb\.(\d+)\.(\d+)\b")
OFF_FACE = re.compile(r"\b(?:oshb|mt):Heb\.")
SEAM = re.compile(r"^(\d+):(\d+)\|(\d+):(\d+)$")
FIRST_SEAM = "1:1|1:2"   # MEASURED at staging (heb_lib selftest): SBLGNT 1:1 ends nine skeleton words before RP's
DUAL_KEYS = ("mt_dual", "greek_dual")


def assert_identity(offset):
    """Refuse unless the crosswalk declares identity, offset zero throughout and no zone (Hebrews, MEASURED)."""
    if offset.get("identity_throughout") is not True or offset.get("ref_offset_zero_throughout") is not True \
            or offset.get("zones") != []:
        raise SystemExit("REFUSED: web_greek_offset_map.json does not declare identity_throughout true, "
                         "ref_offset_zero_throughout true and zones []; this validator has no zone or dual arm and must "
                         "not run")
    return []


def assert_seams(dev):
    """Return the device inventory's allocation seams, or refuse: a list of 'C:V|C:V' strings naming adjacent verses
    (the second the next verse of the same chapter), with the MEASURED 1:1|1:2 among them."""
    seams = (dev.get("totals") or {}).get("allocation_seams")
    bad = [x for x in seams or [] if not SEAM.match(str(x))
           or (lambda m: (int(m.group(1)), int(m.group(2)) + 1) != (int(m.group(3)), int(m.group(4))))(SEAM.match(x))]
    if not isinstance(seams, list) or bad or FIRST_SEAM not in seams or len(set(seams)) != len(seams):
        raise SystemExit("REFUSED: heb_device_inventory.json totals.allocation_seams must be a list of distinct "
                         "'C:V|C:V+1' strings including %s (gap G3); got %r" % (FIRST_SEAM, (seams or bad)))
    return list(seams)


def load_inputs():
    inv = json.loads(INV.read_text(encoding="utf-8"))
    dev = json.loads(DEV.read_text(encoding="utf-8"))
    ready = json.loads(READY.read_text(encoding="utf-8"))["already_settled_for_heb"]
    assert_identity(json.loads(OFFSET.read_text(encoding="utf-8")))
    num = ready["numbering"]
    if num.get("identity_throughout") is not True or num.get("ref_offset_zero_throughout") is not True \
            or num.get("zones") != []:
        raise SystemExit("REFUSED: the readiness record's numbering block does not state identity with zero zones")
    return {"seams": assert_seams(dev), "sbl_absent": set(),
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
    order = [(c, v) for c in sorted(ch) for v in range(1, ch[c] + 1)]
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
                    problems.append("%s %s: carries %s, but Hebrews' refs are identity throughout (no dual applies)"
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
        problems.append("MT-face Heb tokens (oshb:/mt:) on lines %s; Hebrews' refs are WEB = RP = SBLGNT (identity)"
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
                             ("seam_dispositions", ctx["seams"], "seam")):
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
    ctx = {"face": "WEB", "declared_total": 9, "chapters": {3: 3, 4: 3, 5: 3},
           "targets": ["t1"], "kinds": ["CROSS_BOOK"], "items": ["i1"],
           "seams": ["4:1|4:2"], "sbl_absent": set()}
    head = "\n".join("## §%d s" % n for n in SECTIONS)
    md = head + ("\n| P1 | 3:1-4:2 | web:Heb.4.2 |\n| P2 | 4:3-5:3 | rp:Heb.4.3 |"
                 "\n| W1 | 3:1-5:3 | - |\ninternal parent seam 4:2/4:3\n")
    good = {"face": "WEB",
            "parents": [{"id": "P1", "start": "3:1", "end": "4:2", "verses": 5},
                        {"id": "P2", "start": "4:3", "end": "5:3", "verses": 4}],
            "parts": [{"id": "W1", "start": "3:1", "end": "5:3", "verses": 9, "internal_parent_seams": ["4:2/4:3"]}],
            "lens": {"count": 2, "reason": "x" * 40},
            "scrutiny_targets": [{"target": "t1", "section": "§7", "disposition": "d"}],
            "device_review_items": [{"item": "i1", "section": "§2", "disposition": "d"}],
            "seam_dispositions": [{"seam": "4:1|4:2", "section": "§3", "disposition": "d"}]}

    def mut(f):
        p = json.loads(json.dumps(good))
        f(p)
        return p

    def refuses(fn, arg):
        try:
            fn(arg)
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
        ("span_absent", md.replace("| P2 | 4:3-5:3 |", "| P2 | - |"), good, ctx, "span 4:3-5:3 not found"),
        ("dual_on_identity", md, mut(lambda p: p["parents"][0].update(greek_dual="sbl:Heb.3.1-sbl:Heb.4.2")),
         ctx, "carries greek_dual"),
        ("off_face_token", md + "oshb:Heb.4.1 alone\n", good, ctx, "MT-face Heb tokens"),
        ("unreal_token", md + "web:Heb.5.4\n", good, ctx, "token refs that name no verse"),
        ("sbl_past_chapter_end", md + "sbl:Heb.3.4\n", good, ctx, "token refs that name no verse"),
        ("all_faces_ok", md + "rp:Heb.4.1 web:Heb.4.1 sbl:Heb.4.1\n", good, ctx, None),
        ("seam_missing", md, mut(lambda p: p.update(seam_dispositions=[])), ctx, "seam_dispositions: not addressed"),
        ("seam_twice", md, mut(lambda p: p["seam_dispositions"].append(dict(p["seam_dispositions"][0]))), ctx,
         "seam_dispositions: not addressed"),
        ("seam_unknown", md, mut(lambda p: p["seam_dispositions"].append(
            {"seam": "5:1|5:2", "section": "§3", "disposition": "d"})), ctx, "seam_dispositions: entries that match"),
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
    ok = {"identity_throughout": True, "ref_offset_zero_throughout": True, "zones": []}
    res["identity_accepted"] = not refuses(assert_identity, ok)
    res["identity_false_refused"] = refuses(assert_identity, dict(ok, identity_throughout=False))
    res["offset_zero_false_refused"] = refuses(assert_identity, dict(ok, ref_offset_zero_throughout=False))
    res["romans_zone_refused"] = refuses(assert_identity, dict(ok, zones=[
        {"ref": "Heb.13.26", "kind": "web_empty_marker", "offset": 0}]))
    res["zones_missing_refused"] = refuses(assert_identity, {"identity_throughout": True,
                                                              "ref_offset_zero_throughout": True})
    seams = {"totals": {"allocation_seams": ["1:1|1:2"]}}
    res["seams_accepted"] = assert_seams(seams) == ["1:1|1:2"] if not refuses(assert_seams, seams) else False
    res["seams_without_1_1_refused"] = refuses(assert_seams, {"totals": {"allocation_seams": ["2:1|2:2"]}})
    res["seams_missing_refused"] = refuses(assert_seams, {"totals": {}})
    res["seam_not_adjacent_refused"] = refuses(assert_seams, {"totals": {"allocation_seams": ["1:1|1:2", "2:1|2:3"]}})
    res["seam_cross_chapter_refused"] = refuses(assert_seams, {"totals": {"allocation_seams": ["1:1|1:2", "1:14|2:1"]}})
    res["seam_duplicate_refused"] = refuses(assert_seams, {"totals": {"allocation_seams": ["1:1|1:2", "1:1|1:2"]}})
    res["seam_malformed_refused"] = refuses(assert_seams, {"totals": {"allocation_seams": ["1:1|1:2", "Heb.1.1"]}})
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
