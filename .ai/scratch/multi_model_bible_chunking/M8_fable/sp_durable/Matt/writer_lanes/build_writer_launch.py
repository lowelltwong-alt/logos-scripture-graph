#!/usr/bin/env python3
"""Build one Matthew writer part's brief and launch message from BRIEF_W.template.md, pins MEASURED from disk.

Ported 2026-12-09 from Rom/writer_lanes/build_writer_launch.py (lane matt_writer_tooling_w0_a1, claude-opus-5-5,
grader_fallback (OW-25)). It imports from Matt/phase0_lanes/build_launch.py the names the Romans builder imports from
its own Phase 0 builder (MESSAGE, write_once, sha, LEDGER, COMMON, STOPS, lands, M8, worker_block) and one more,
ZONE_TEXT (the {{ZONES}}, {{SBL_ABSENT}} and {{PMARKS}} text that builder measures from the Matthew files at import).
Every part fact is read from strategy_plan_Matt.json, book_strategy_Matt.md and matt_device_inventory.json at build
time: the part's range, parents and seams, the C12 part boundaries (asserted equal to §9's list), the read-only context
parents, the §6 unit_type line, the two §7 low-region lines, §8 verbatim and the attribution lines. Romans' {{C_SEAMS}}
(its C10 seam-grade ceiling) has no Matthew counterpart and is gone.

E-65 refusal: the rendered brief is refused if it names another book of this campaign (OTHER_BOOK: Romans and the
others, by name or abbreviation) or carries another book's tooling or reference shape (OTHER_TOOLING). Matthew's own
text and strategy name John (the Baptist), Mark and Luke (the synoptic counterparts, C8) and Daniel (24:15), so those
four names are allowed bare and refused only in a tooling or reference shape: a directory (John\\, Mark/), a ref
(Mark.4.35), a file prefix (john_, mark_lib, _rom) or another book's artifact name (book_strategy_X, pmarks_X, X_rp.txt).

WRITE SITES (E-67): BK/writer_lanes/BRIEF_<part>[_e<N>].md and BK/writer_lanes/launch_message_<part>[_e<N>].txt (BK is
the Matthew book directory, SP/Matt by default), each through build_launch.write_once, which refuses a file that exists
with other bytes and otherwise creates BK/writer_lanes if absent and writes. It creates no other directory (the
writer's OUT is not created here). --dry-run writes nothing and prints JSON. A real build first runs the pin guard
(campaign/_inflight_pin_guard.py, must be CLEAR), then writes the brief and the message, then runs
campaign/_brief_pin_check.py and campaign/_launch_message_check.py --book Matt and prints their verdicts and the
digests. Child processes run with -B and PYTHONDONTWRITEBYTECODE=1 and print only.

usage: build_writer_launch.py --part W01..W12 [--execution N] [--dry-run [--template FILE]] [--book-dir DIR]
       (--part ALL renders W01..W12, --dry-run only)
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
_pre = argparse.ArgumentParser(add_help=False)
_pre.add_argument("--book-dir")
BK = Path(_pre.parse_known_args()[0].book_dir or HERE.parent).resolve()
SP = BK.parent
sys.path.insert(0, str(BK / "phase0_lanes"))
from build_launch import (MESSAGE, lane_sentence, OPUS, write_once, sha, LEDGER, COMMON, STOPS, lands, M8, worker_block,  # noqa: E402
                          ZONE_TEXT)

REC = BK / "matt_writer_attempt_receipts.jsonl"
SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_w")
WORK = "drafting candidate chunk rows (text-structure units) for one part of the book"
RO = "READ ONLY - NEVER RUN"
SUITE = ["citation_sweep", "normalize_greek_in_json", "check_web_quotes", "check_refs_mirror", "check_marks",
         "check_universals", "ngram7", "cap_sweep", "check_register", "check_role_tokens", "check_placeholders"]
OTHER_BOOK = re.compile(r"\b(?:Rom|Romans|1Cor|1 Corinthians|Corinthians|Rev|Revelation|Heb|Hebrews|Dan|Ezek|Ezekiel"
                        r"|Lam|Lamentations|Acts)\b")
OTHER_TOOLING = re.compile(r"\b(?:John|Mark|Luke|Daniel)(?=[\\/_]|\.\d+\.\d+)"
                           r"|\b(?:john|mark|luke|rom|heb|rev|acts|dan|ezek|lam|1cor)_[a-z]"
                           r"|_(?:rom|john|mark|luke|heb|rev|dan|ezek|lam|1cor)\b"
                           r"|\b(?:book_strategy|strategy_plan|pmarks)_(?!Matt\b)\w+"
                           r"|\b(?!Matt_)[A-Z][A-Za-z0-9]*_(?:rp|sbl|web_clean)\.txt")
plan = json.loads((BK / "strategy_plan_Matt.json").read_text(encoding="utf-8"))
PARTS = [p["id"] for p in plan["parts"]]
PINS = [
    ("Matt/tools/TOOLKIT.md", "READ whole, first", "the book facts, the hazards and the tools' contracts"),
    ("Matt/book_strategy_Matt.md", "READ whole", "the BINDING book strategy"),
    ("Matt/strategy_plan_Matt.json", "READ", "the strategy's machine plan: parents, parts, scrutiny targets, device "
     "review items, zone dispositions, cal_no_onset"),
    ("Matt/Matt_rp.txt", "READ; splice every Greek string from it", "the RP text, the primary Greek witness"),
    ("Matt/Matt_sbl.txt", "READ; splice a disclosed SBLGNT reading from it, signs kept",
     "the SBLGNT text, the secondary Greek witness; it prints no 17:21, 18:11 or 23:14"),
    ("Matt/Matt_web_clean.txt", "READ", "the WEB text, cleaned"),
    ("Matt/verse_inventory.json", "READ", "the verse counts per chapter, WEB face"),
    ("Matt/web_greek_verse_check.json", "READ", "the WEB/RP/SBLGNT verse-count check per chapter"),
    ("Matt/web_greek_offset_map.json", "READ", "the WEB/Greek crosswalk (offset zero, not identity; three "
     "SBLGNT-absent zones)"),
    ("Matt/pmarks_Matt.json", "READ", "the RP pilcrows, the WEB paragraph starts, the SBLGNT variant sites, the "
     "RP/SBLGNT difference verses"),
    ("Matt/matt_device_inventory.json", "READ", "the EXTRACTED devices: families, formulae, totals, attribution"),
    ("Matt/lexical/lexical_layer.py", "RUN in place, its `verse` and `lemma` commands only (both only print); never "
     "`build` or `--selftest`", "the original-language layer (OW-45): parsing, lemmas, glosses and every occurrence"),
    ("Matt/lexical/MANIFEST.v1.json", "READ only through the layer's two commands", "the digests the layer checks its "
     "products against"),
    ("Matt/lexical/matt_words.v1.jsonl", "READ only through the layer's two commands", "the layer's words, per witness"),
    ("Matt/lexical/matt_lemmas.v1.jsonl", "READ only through the layer's two commands", "the layer's lemmas and "
     "occurrences"),
    ("Matt/tools/matt_lib.py", "READ; you may import it (python -B with PYTHONDONTWRITEBYTECODE=1); never run its "
     "selftest", "the Matthew library: verse order, witnesses, marks, the Greek-run pattern, norm_english"),
    ("../greek_substrate/tools/greek_lib.py", RO + "; matt_lib imports it at load time; never call its load_* "
     "functions", "the shared Greek library"),
    ("Matt/tools/check_tiling.py", "RUN on a private copy in OUT\\work only", "the tiling check"),
    ("Matt/tools/run_validator_suite.py", "RUN on a private copy in OUT\\work only (it writes its report beside it)",
     "the validator suite"),
] + [("Matt/tools/%s.py" % m, RO, "a validator suite member") for m in SUITE] + [
    ("Matt/writer_lanes/_validate_writer_part_matt.py", "RUN on a private copy in OUT\\work only (it writes "
     "nothing; it runs check_tiling.py itself)", "the part validator: book_strategy_Matt.md §10 C1-C12 and §6"),
] + list(COMMON)


def cv(s):
    return tuple(int(n) for n in s.split(":"))


def section(strat, n):
    a = strat.index("\n## §%d " % n)
    return strat[a + 1:strat.index("\n## §", a + 1)].rstrip("\n")


def bounds():
    b = ["%s/%s" % (plan["parts"][i]["end"], plan["parts"][i + 1]["start"]) for i in range(len(PARTS) - 1)]
    strat = (BK / "book_strategy_Matt.md").read_text(encoding="utf-8")
    m = re.search(r"Every part boundary \(([^)]*)\)", section(strat, 9))
    if not m or m.group(1).split(", ") != b:
        raise SystemExit("REFUSED: §9's part boundaries disagree with the plan's parts")
    return b


def part_facts(part):
    i = PARTS.index(part)
    p = plan["parts"][i]
    par = {x["id"]: x for x in plan["parents"]}
    b = bounds()
    lines = ["- Part **%s**: WEB %s-%s (`Matt.%d.%d-Matt.%d.%d`), %d verses (strategy_plan_Matt.json `parts`)."
             % (part, p["start"], p["end"], *cv(p["start"]), *cv(p["end"]), p["verses"]),
             "- Parents (`parent_collection` opens with the id, then the title in parentheses):"]
    for pid in p["parents"]:
        x = par[pid]
        lines.append("  - %s (%s): %s-%s, %d verses" % (pid, x["title"], x["start"], x["end"], x["verses"]))
    seams = p.get("internal_parent_seams") or []
    lines.append("- Internal parent seams: %s." % (", ".join(str(s) for s in seams) if seams else "none"))
    lines.append("- Part boundaries (C12; name each exactly as written here): %s; %s."
                 % ("in: `%s` (your first row)" % b[i - 1] if i > 0 else "in: none (the book's first verse)",
                    "out: `%s` (your last row)" % b[i] if i < len(PARTS) - 1 else "out: none (the book's last verse)"))
    ctx = []
    if i > 0:
        x = par[plan["parts"][i - 1]["parents"][-1]]
        ctx.append("%s (%s) %s-%s, before your part" % (x["id"], x["title"], x["start"], x["end"]))
    if i < len(PARTS) - 1:
        x = par[plan["parts"][i + 1]["parents"][0]]
        ctx.append("%s (%s) %s-%s, after your part" % (x["id"], x["title"], x["start"], x["end"]))
    lines.append("- Read-only context (weigh your outer seams from both sides; write no row for it): %s."
                 % "; ".join(ctx))
    lines.append("- Read the plan's `scrutiny_targets` and `device_review_items` entries that fall in your range, and "
                 "§9 of the strategy for the part plan.")
    return "\n".join(lines)


def strategy_slices():
    strat = (BK / "book_strategy_Matt.md").read_text(encoding="utf-8")
    s7 = section(strat, 7).split("\n")
    low = [x for x in s7 if x.startswith("Rows expected to be low or medium_low") or x.startswith("Added in a2")]
    if len(low) != 2:
        raise SystemExit("REFUSED: §7 does not carry exactly the two low-region lines (found %d)" % len(low))
    m = re.search(r"^unit_type values \(one per row\): .*$", section(strat, 6), re.M)
    if not m:
        raise SystemExit("REFUSED: §6 carries no 'unit_type values (one per row):' line")
    return "\n\n".join("  > " + x for x in low), m.group(0), section(strat, 8)


def render(part, attempt, execution, out, tpl):
    rows = ["| input | sha256 |", "|---|---|"]
    uses = ["", "How you may use each input:", ""]
    digests, missing = {}, []
    for rel, use, what in PINS:
        win = "SP\\" + rel.replace("/", "\\")
        try:
            d = sha((SP / rel).resolve().read_bytes())
        except OSError:
            missing.append(rel)
            continue
        digests[rel] = d
        rows.append("| `%s` | `%s` |" % (win, d))
        uses.append("- `%s`: %s. %s." % (win, use, what[0].upper() + what[1:]))
    eff = worker_block(M8)
    inv = json.loads((BK / "matt_device_inventory.json").read_text(encoding="utf-8"))
    low, units, s8 = strategy_slices()
    for k in ("{{ZONES}}", "{{SBL_ABSENT}}", "{{PMARKS}}"):
        if k not in ZONE_TEXT:
            raise SystemExit("REFUSED: build_launch.ZONE_TEXT carries no %s" % k)
    for k, v in ZONE_TEXT.items():
        tpl = tpl.replace(k, v)
    s, e = cv(plan["parts"][PARTS.index(part)]["start"]), cv(plan["parts"][PARTS.index(part)]["end"])
    rep = {"{{PART_FACTS}}": part_facts(part), "{{SECTION7_LOW}}": low, "{{UNIT_TYPES}}": units, "{{SECTION8}}": s8,
           "{{PINS}}": "\n".join(rows + uses), "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out,
           "{{ATTR_GREEK}}": inv["attribution"]["greek"], "{{ATTR_ENGLISH}}": inv["attribution"]["english"],
           "{{SP}}": str(SP), "{{OUT}}": str(out), "{{DELIVERABLE}}": "draft_rows_%s.jsonl" % part,
           "{{RANGE}}": "Matt.%d.%d-Matt.%d.%d" % (s + e), "{{ATTEMPT}}": attempt, "{{EXECUTION}}": execution,
           "{{PART}}": part}
    for k, v in rep.items():
        tpl = tpl.replace(k, v)
    return tpl, eff, digests, missing


def refusals(body):
    out = []
    for rx, why in ((OTHER_BOOK, "names another book of this campaign (E-65)"),
                    (OTHER_TOOLING, "carries another book's tooling or reference shape (E-65)")):
        for m in rx.finditer(body):
            ln = body.count("\n", 0, m.start()) + 1
            out.append("line %d: %r %s" % (ln, m.group(0), why))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True, choices=PARTS + ["ALL"], help="ALL renders W01..W12 (--dry-run only)")
    ap.add_argument("--execution", type=int, default=1)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--template", help="a template to render instead of BRIEF_W.template.md (--dry-run only)")
    ap.add_argument("--book-dir", help="the Matthew book directory (default: this file's parent's parent)")
    a = ap.parse_args()
    if a.execution < 1:
        raise SystemExit("REFUSED: --execution must be >= 1")
    if (a.part == "ALL" or a.template) and not a.dry_run:
        raise SystemExit("REFUSED: --part ALL and --template are --dry-run only")
    tpl0 = Path(a.template or (HERE / "BRIEF_W.template.md")).read_text(encoding="utf-8")
    tag = "" if a.execution == 1 else "_e%d" % a.execution
    if a.dry_run:
        res = []
        for part in (PARTS if a.part == "ALL" else [a.part]):
            attempt = "matt_writer_%s_a1" % part
            body, _, digests, missing = render(part, attempt, "%s#e%d" % (attempt, a.execution),
                                               SCR / ("lane_" + part + tag), tpl0)
            res.append({"part": part, "rendered_sha256": sha(body.encode("utf-8")), "lines": body.count("\n"),
                        "unfilled_placeholders": sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", body)))
                        + (["{{"] if "{{" in body and not re.search(r"\{\{[A-Z0-9_]+\}\}", body) else []),
                        "e1_count": body.count("execution `%s#e1`." % attempt), "pins": len(digests),
                        "missing_pins": missing, "refusals": refusals(body), "pin_digests": digests})
        print(json.dumps({"dry_run": True, "writes": "none", "parts": res,
                          "verdict": "RENDERED" if all(not r["unfilled_placeholders"] and not r["missing_pins"]
                                                       and not r["refusals"] and r["e1_count"] == 1 for r in res)
                          else "REFUSED"}, ensure_ascii=False, indent=1))
        return 0 if all(not r["unfilled_placeholders"] and not r["missing_pins"] and not r["refusals"]
                        and r["e1_count"] == 1 for r in res) else 1
    part = a.part
    attempt = "matt_writer_%s_a1" % part
    out = SCR / ("lane_" + part + tag)
    body, eff, digests, missing = render(part, attempt, "%s#e1" % attempt, out, tpl0)
    if missing:
        raise SystemExit("REFUSED: pinned inputs unreadable: %s" % missing)
    if "{{" in body:
        raise SystemExit("REFUSED: an unfilled placeholder remains")
    bad = refusals(body)
    if bad:
        raise SystemExit("REFUSED: %s" % "; ".join(bad[:5]))
    e1 = "execution `%s#e1`." % attempt
    if body.count(e1) != 1 or body.count("#e1") != 1:
        raise SystemExit("REFUSED: the template must name %s#e1 exactly once" % attempt)
    if a.execution > 1:
        prev = "%s#e%d" % (attempt, a.execution - 1)
        recs = [json.loads(x) for x in REC.read_text(encoding="utf-8").splitlines() if x.strip()]
        land = [r for r in recs if lands(r) and prev in (r.get("execution_id"), r.get("amends_execution_id"))]
        why = [v for k, v in STOPS.items() if len(land) == 1 and str(land[0].get("outcome") or "").startswith(k + " ")]
        if len(why) != 1:
            raise SystemExit("REFUSED: %s needs exactly one landing row whose outcome opens with one of: %s"
                             % (prev, ", ".join(STOPS)))
        body = body.replace(e1, "execution `%s#e%d`. This is a relaunch: execution #e%d was %s and landed no "
                                "deliverable, so OUT starts empty and nothing of #e%d's is yours to use."
                            % (attempt, a.execution, a.execution - 1, why[0], a.execution - 1))
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    run = lambda *x: subprocess.run([sys.executable, "-B", *x], cwd=str(SP), capture_output=True,  # noqa: E731
                                    text=True, encoding="utf-8", env=env)
    brief = BK / "writer_lanes" / ("BRIEF_%s%s.md" % (part, tag))
    rel = brief.relative_to(SP).as_posix()
    g = run("campaign/_inflight_pin_guard.py", "--book", "Matt", "--target", rel)
    try:
        gv = json.loads(g.stdout).get("verdict")
    except ValueError:
        gv = None
    if gv != "CLEAR":
        raise SystemExit("REFUSED by pin guard: %s %s" % (g.stdout[-300:], g.stderr[-300:]))
    if "LANE-MODEL:" in body:
        raise SystemExit("REFUSED: the template already names a lane model")
    body = body.split("\n", 1)[0] + "\n\nLANE-MODEL: %s\n" % OPUS + body.split("\n", 1)[1]
    write_once(brief, body.encode("utf-8"))
    bsha = sha(brief.read_bytes())
    msg = MESSAGE.format(ledger=str(LEDGER), brief=str(brief), sha=bsha, work=WORK, efficiency=eff, out=str(out),
                         lane=lane_sentence("Matt", "writer", OPUS))
    mfile = BK / "writer_lanes" / ("launch_message_%s%s.txt" % (part, tag))
    write_once(mfile, msg.encode("utf-8"))
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "Matt", "--message", str(mfile))
    pj, lj = json.loads(pc.stdout or "{}"), json.loads(lm.stdout or "{}")
    print(json.dumps({"part": part, "attempt": attempt, "execution": "%s#e%d" % (attempt, a.execution),
                      "brief": str(brief), "brief_sha256": bsha, "pins": len(digests), "message": str(mfile),
                      "message_sha256": sha(mfile.read_bytes()), "pin_guard": gv,
                      "brief_pin_check": pj.get("verdict"), "launch_message_check": lj.get("verdict"),
                      "launch_message_gaps": lj.get("gaps")}, ensure_ascii=False, indent=1))
    return 0 if lj.get("verdict") == "MATCH" else 1


if __name__ == "__main__":
    raise SystemExit(main())
