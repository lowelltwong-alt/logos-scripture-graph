#!/usr/bin/env python3
"""Build one Acts writer part's brief and launch message from BRIEF_W.template.md (M8_fable, OW-48).

  python -B build_writer_launch.py --part W01 [--execution N --retry-reason TEXT] [--template FILE] [--dry-run]
  python -B build_writer_launch.py --part all --dry-run

Ported 2026-12-10 from Rom/writer_lanes/build_writer_launch.py (lane acts_writer_tooling_w0_a1#e2, claude-opus-5-5,
grader_fallback (OW-25)). The template's facts come from the pinned Acts files at build time: the part's §9 rows of
book_strategy_Acts.md, its parents, seams, zones and panel notices from strategy_plan_Acts.json, and §7 verbatim. The
message helpers, the ledger path, the common pins (common(grant, rng)), the grant (_grant()), the stop reasons, lands
and the efficiency worker block are imported from ../phase0_lanes/build_launch.py, so both waves launch under one
contract; nothing imported is redefined here. A relaunch (--execution N > 1) needs a landing row of #e(N-1) whose
outcome starts with a STOPS reason in SP/Acts/acts_writer_attempt_receipts.jsonl (read only).

WRITE SITES (E-67): without --dry-run, exactly two files, both create-only through write_once (identical bytes may be
re-written; different bytes are refused): SP/Acts/writer_lanes/BRIEF_W<nn>.md and launch_message_W<nn>.txt (with an
_e<N> suffix for a relaunch). write_once creates their parent directory if absent (it is this file's own directory).
--dry-run writes nothing. Importing build_launch reads the Acts files and inserts SP/campaign on sys.path; it writes
nothing. The child processes (_inflight_pin_guard.py, _brief_pin_check.py, _launch_message_check.py) are read-only
and run with -B and PYTHONDONTWRITEBYTECODE=1. The writer's OUT directory is named, never created: the writer is told
it exists (E-19); the orchestrator creates it (ASSUMED root, flagged in the W0 report).
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
BK = HERE.parent
sys.path.insert(0, str(BK / "phase0_lanes"))
from build_launch import MESSAGE, write_once, sha, LEDGER, common, _grant, STOPS, lands, M8, worker_block  # noqa: E402

PINS_RUNNER = [("Acts/writer_lanes/run_py.sh", "RUN", "the one way to run a script file; it refuses everything else"),
               ("Acts/p0_scripts/check_signs_and_forms_acts.py", "RUN in place", "tests what you say about SBLGNT signs and counts; writes nothing"),
               ("Acts/p0_scripts/check_place_claims_acts.py", "READ", "imported by the tool above")]
# A lane that stopped itself at one of its brief's hard stops is followed by a fresh execution, as K1 was by K1C on 2026-12-10.
STOPS = {**STOPS, "STOPPED_AT_LANE_HARD_STOP": "stopped at its own hard stop"}
SP = BK.parent
REC = BK / "acts_writer_attempt_receipts.jsonl"
SCR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w"
WORK = "writing candidate chunk rows for one part of the book under a binding strategy, with deterministic self-checks"
# E-65: a scripture reference into another campaign book. Acts itself names John, Mark, Luke, Matthew, the Hebrews,
# the Romans and Corinth as persons, peoples and places, so those names refuse only with a chapter number; Luke is
# exempt (the Luke 24 overlap is sanctioned prose metadata, strategy §4).
OTHER_BOOK = re.compile(r"\b(?:Dan|Daniel|Ezek|Ezekiel|1 ?Cor|1 Corinthians|Rev|Revelation)\b"
                        r"|\b(?:Rom|Romans|Heb|Hebrews|Matt|Matthew|John|Mark)[ .]\d")
SUITE = ["check_web_quotes.py", "check_refs_mirror.py", "check_marks.py", "check_universals.py", "check_register.py",
         "check_role_tokens.py", "check_placeholders.py", "cap_sweep.py", "citation_sweep.py", "ngram7.py"]
PINS = ([("Acts/tools/TOOLKIT.md", "READ whole, FIRST", "book facts, hazards and the tools' contracts"),
         ("Acts/book_strategy_Acts.md", "READ whole", "the BINDING strategy"),
         ("Acts/strategy_plan_Acts.json", "READ", "parents, parts, zone dispositions, panel notices")]
        + [("Acts/" + f, "READ through acts_lib and your own scripts", w) for f, w in [
            ("Acts_rp.txt", "RP, the Greek quoted"), ("Acts_sbl.txt", "SBLGNT, quoted only to disclose"),
            ("Acts_web_clean.txt", "WEB, the English face"), ("pmarks_Acts.json", "marks, signs and differences"),
            ("web_greek_offset_map.json", "the zones"), ("acts_device_inventory.json", "devices and attribution"),
            ("verse_inventory.json", "verse inventory"), ("web_greek_verse_check.json", "verse check")]]
        + [("Acts/tools/acts_lib.py", "IMPORT from your scripts", "the Acts witness loader"),
           ("../greek_substrate/tools/greek_lib.py", "IMPORTED by acts_lib; never run", "Greek helpers"),
           ("Acts/tools/check_tiling.py", "RUN on a private copy", "tiling"),
           ("Acts/tools/run_validator_suite.py", "RUN on a private copy (writes <copy>.validator_report.json)",
            "the suite")]
        + [("Acts/tools/" + f, "READ ONLY; run only by run_validator_suite.py", "suite member") for f in SUITE]
        + [("Acts/writer_lanes/_validate_writer_part_acts.py", "RUN on a private copy", "the part validator"),
           ("Acts/lexical/lexical_layer.py", "RUN in place, its `verse` and `lemma` commands only (both only print); "
            "never `build` or `--selftest`", "the original-language layer (OW-45)"),
           ("Acts/lexical/MANIFEST.v1.json", "READ only through the layer's two commands", "the digests the layer "
            "checks its data against"),
           ("Acts/lexical/acts_words.v1.jsonl", "READ only through the layer's two commands", "the layer's words, per "
            "witness"),
           ("Acts/lexical/acts_lemmas.v1.jsonl", "READ only through the layer's two commands", "the layer's lemmas and "
            "their occurrences")])
PIN_ROW = re.compile(r"^\| `SP\\([^`]+)` \| `([0-9a-f]{64})` \|", re.M)
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")


def run(rel, *args):
    p = subprocess.run([sys.executable, "-B", rel, *args], cwd=str(SP), capture_output=True, text=True,
                       encoding="utf-8", env=ENV)
    try:
        return json.loads(p.stdout)
    except ValueError:
        return {"verdict": "CRASH", "rc": p.returncode, "stderr": p.stderr[-400:]}


def cvd(s):
    return "Acts." + s.replace(":", ".")


def part_facts(part, plan, strat):
    p = next(x for x in plan["parts"] if x["id"] == part)
    s9 = strat[strat.index("\n## §9 "):strat.index("\n## §10 ")].split("\n")
    out = ["Part %s tiles WEB %s-%s (%d verses), parents %s. From strategy §9 (verbatim):" % (
        part, p["start"], p["end"], p["verses"], ", ".join(p["parents"])), ""]
    for i, ln in enumerate(s9):
        if ln.startswith("| %s " % part):
            j = i
            while j > 0 and s9[j - 1].startswith("|"):
                j -= 1
            out += s9[j:j + 2] + [ln, ""]
    out.append("Its parents, from strategy_plan_Acts.json:")
    out += ["- %s %s-%s (%d verses): %s" % (x["id"], x["start"], x["end"], x["verses"], x["title"])
            for x in plan["parents"] if x["id"] in p["parents"]]
    out.append("- internal parent seams: %s" % (json.dumps(p.get("internal_parent_seams"), ensure_ascii=False)))
    vs = lambda r: tuple(int(n) for n in re.findall(r"\d+", r)[-2:])  # noqa: E731  "8:37" and "Acts.8.37"
    lo, hi = vs(p["start"]), vs(p["end"])
    zd = [z for z in plan["zone_dispositions"] if lo <= vs(z["ref"]) <= hi]
    pn = [v for v in plan["cal_no_onset"]["verses_web"] if lo <= vs(v) <= hi]
    out.append("- zone dispositions in this part: %s" % (json.dumps(zd, ensure_ascii=False) if zd else "none"))
    out.append("- panel notices in this part (close their parent, open nothing): %s" % (", ".join(pn) or "none"))
    return "\n".join(out), "%s-%s" % (cvd(p["start"]), cvd(p["end"]))


def build(part, ctx, a, tmpl):
    grant, rng, authority, eff, plan, strat = ctx
    attempt = "acts_writer_%s_a1" % part
    tag = "" if a.execution == 1 else "_e%d" % a.execution
    out = Path(SCR) / ("lane_%s%s" % (part, tag))
    facts, rng_txt = part_facts(part, plan, strat)
    s7 = strat[strat.index("\n## §7 ") + 1:strat.index("\n## §8 ")].split("\n")[1:]
    # The installed _brief_pin_check.py reads ONLY two-column rows (its ROW pattern ends at the digest cell), so the
    # use of each file goes in a list below the table (mirror run 2 measured NO_TABLE on a three-column table).
    pins, rows, uses = PINS + PINS_RUNNER + common(grant, rng) + [(p, "READ; copy it into your work folder", "left by the stopped execution before this one") for p in a.also_pin], ["| File | sha256 |", "|---|---|"], ["", "How each pinned file is "
                                                                                       "used:", ""]
    for rel, use, why in pins:
        b = (SP / rel).read_bytes()
        if b"\r" in b:
            raise SystemExit("REFUSED: %s holds CR bytes; digests are recorded on LF bytes only (E-73)" % rel)
        rows.append("| `SP\\%s` | `%s` |" % (rel.replace("/", "\\"), sha(b)))
        uses.append("- `SP\\%s`: %s; %s." % (rel.replace("/", "\\"), use, why))
    rows += uses
    fill = {"{{PART}}": part, "{{ATTEMPT}}": attempt, "{{EXECUTION}}": attempt + "#e1", "{{EFFICIENCY}}": eff,
            "{{OUT}}": str(out), "{{DELIVERABLE}}": part + "_rows.jsonl", "{{SP}}": str(SP), "{{PINS}}": "\n".join(rows),
            "{{PART_FACTS}}": facts, "{{SECTION7}}": "\n".join(("  > " + x).rstrip() for x in s7).rstrip(),
            "{{RANGE}}": rng_txt}
    body = tmpl
    for k, v in fill.items():
        if k not in body:
            raise SystemExit("REFUSED: the template has no %s" % k)
        body = body.replace(k, v)
    left = sorted(set(re.findall(r"\{\{[A-Z0-9_]+\}\}", body)))
    if left:
        raise SystemExit("REFUSED: unfilled placeholders %s" % left)
    m = OTHER_BOOK.search(body)
    if m:
        raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % m.group(0))
    e1 = "execution `%s#e1`." % attempt
    if body.count(e1) != 1 or body.count("#e1") != 1:
        raise SystemExit("REFUSED: the brief must name %s#e1 exactly once" % attempt)
    if a.execution > 1:
        prev = "%s#e%d" % (attempt, a.execution - 1)
        recs = [json.loads(x) for x in REC.read_text(encoding="utf-8").splitlines() if x.strip()]
        land = [r for r in recs if lands(r) and prev in (r.get("execution_id"), r.get("amends_execution_id"))]
        why = [v for k, v in STOPS.items() if len(land) == 1 and str(land[0].get("outcome") or "").startswith(k + " ")]
        if not why or not a.retry_reason:
            raise SystemExit("REFUSED: %s has no single landing row whose outcome starts with one of %s, or no "
                             "--retry-reason" % (prev, ", ".join(STOPS)))
        body = body.replace(e1, "execution `%s#e%d`. This is a relaunch: execution #e%d was %s and landed no "
                            "deliverable (%s)." % (attempt, a.execution, a.execution - 1, why[0], a.retry_reason))
    got = PIN_ROW.findall(body)
    pins_ok = len(got) == len(pins) and all(sha((SP / Path(r.replace("\\", "/"))).read_bytes()) == d for r, d in got)
    data = body.encode("utf-8")
    brief = HERE / ("BRIEF_%s%s.md" % (part, tag))
    mfile = HERE / ("launch_message_%s%s.txt" % (part, tag))
    msg = MESSAGE.format(work=WORK, authority=authority, brief=str(brief), sha=sha(data), efficiency=eff, out=str(out))
    res = {"part": part, "execution": attempt + "#e%d" % a.execution, "range": rng_txt, "out": str(out),
           "brief": str(brief), "brief_sha256": sha(data), "brief_lines": body.count("\n"), "pins": len(got),
           "pins_ok": pins_ok, "unfilled": left, "message_sha256": sha(msg.encode("utf-8")),
           "ledger": "%s lines %d-%d" % (LEDGER.name, *rng)}
    if not pins_ok:
        raise SystemExit("REFUSED: the pin table does not re-verify: %s" % json.dumps(res))
    if a.dry_run:
        return res
    g = run("campaign/_inflight_pin_guard.py", "--book", "Acts", "--target", "Acts/writer_lanes/" + brief.name)
    if g.get("verdict") != "CLEAR":
        raise SystemExit("REFUSED: the in-flight pin guard is not CLEAR: %s" % json.dumps(g)[:400])
    write_once(brief, data)
    write_once(mfile, msg.encode("utf-8"))
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "Acts", "--message", str(mfile))
    res.update(pin_guard=g.get("verdict"), pin_check=pc.get("verdict"), launch_check=lm.get("verdict"),
               message=str(mfile))
    if pc.get("verdict") != "MATCH" or lm.get("verdict") != "MATCH":
        res.update(pin_check_report=pc, launch_check_report=lm)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True, choices=["W%02d" % i for i in range(1, 13)] + ["all"])
    ap.add_argument("--execution", type=int, default=1)
    ap.add_argument("--retry-reason")
    ap.add_argument("--also-pin", action="append", default=[], help="SP-relative file to pin besides the usual ones")
    ap.add_argument("--template", default=str(HERE / "BRIEF_W.template.md"))
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.part == "all" and not a.dry_run:
        raise SystemExit("REFUSED: --part all is for --dry-run only; launch one part at a time")
    tmpl = Path(a.template).read_bytes()
    if b"\r" in tmpl:
        raise SystemExit("REFUSED: the template holds CR bytes")
    plan = json.loads((BK / "strategy_plan_Acts.json").read_text(encoding="utf-8"))
    strat = (BK / "book_strategy_Acts.md").read_text(encoding="utf-8")
    ctx = _grant("writer") + (worker_block(M8), plan, strat)   # OW-49: the message names the lane's role
    parts = ["W%02d" % i for i in range(1, 13)] if a.part == "all" else [a.part]
    res = [build(p, ctx, a, tmpl.decode("utf-8")) for p in parts]
    print(json.dumps(res if len(res) > 1 else res[0], ensure_ascii=False, indent=1))
    bad = [r for r in res if not a.dry_run and (r.get("pin_check") != "MATCH" or r.get("launch_check") != "MATCH")]
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
