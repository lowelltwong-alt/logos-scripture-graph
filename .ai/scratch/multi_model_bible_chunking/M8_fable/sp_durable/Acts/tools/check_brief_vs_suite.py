#!/usr/bin/env python3
"""Does the author brief carry a duty for every check the validator suite will measure it by?

Acts port (T2) of the Romans control (the Romans port of the John control), by Acts/tools/_adapt_tools_acts.py:
book tokens and paths now name Acts, and the language_zones duty stays declared out of scope (Acts is in one
language; its numbering zones are checked per ref by refs_mirror and role_tokens, not by an author duty here).
Lineage, kept: Daniel ported this from the Ezek control (Dan/tools/_adapt_tools_dan.py). The history below is
EZEKIEL's; the Daniel changes were the language_zones duties (three all_of groups), a refusal in place of the
silent last-report fallback, and a path read from this file's location. E-67 (2026-09-28): a smoke run on
Ezekiel's brief wrote Daniel's report into SP, so a missing brief now refuses cleanly, the report is written
only for a brief inside this book's SP directory, and `--selftest` proves both.

THIS IS THE CONTROL WHOSE ABSENCE CAUSED THREE REGRESSIONS. I wrote the Ezekiel author brief from the RULINGS.
The rulings say what to repair; the SUITE decides what "correct" looks like mechanically. Three checks that were
GREEN went red because the brief never named their duty:

  * citation_sweep - the literal phrase "single-witness" on any mark/paseq/puncta entry. Not named, and the
    brief's six-word annotation cap made it impossible to write. 46 entries failed.
  * register       - no staged file names, internal rule labels or process talk in row prose. Not named, and
    the brief actively told authors to cite rules by name. 96 flags from a baseline of zero.
  * hebrew_normalize - every Hebrew run byte-identical to the witness; never hand-typed. Not named. 8 defects.

THE SHAPE, for the third time in this book: an artifact built from PART of its governing set, where the part I
used was the part I was thinking about (ledger E-32, E-33). The cure has to be generated from the OTHER part.

WHAT THIS DOES. It reads the suite runner to discover the suite's own member list - not a list I maintain - and
for each member requires either (a) the brief carries an explicit duty, matched by a phrase this file pins to
that member, or (b) the member is declared OUT OF SCOPE with a reason. A member that is neither FAILS.

WHAT IT CANNOT DO. It cannot tell whether the duty as written is SUFFICIENT - only that the brief speaks to the
check at all. That is a real limit and it is stated rather than papered over: this control would have caught all
three of this book's regressions, because in each case the brief said nothing whatsoever.
"""
import json
import re
import sys
from pathlib import Path

EZ = Path(__file__).resolve().parent.parent
SUITE = EZ / "tools" / "run_validator_suite.py"
BRIEF = Path(sys.argv[1]) if len(sys.argv) > 1 else (EZ / "AUTHOR_WAVE_BRIEF.v1.md")

# Each suite member -> the phrases that show the brief speaks to it, or an out-of-scope reason.
# A member whose duty is genuinely not the author's business is declared here WITH its reason, so the
# declaration is reviewable rather than implicit in a silence.
EXPECTED = {
    "citation_sweep": {"phrases": ["single-witness"],
                       "duty": "the literal single-witness disclosure on any mark, paseq or puncta entry"},
    "register": {"phrases": ["register rule", "scholar-facing record"],
                 "duty": "no staged file names, internal rule labels or process talk in row prose"},
    # K2-D3 (predecessor ruling, inherited): the suite's normalizer member is greek_normalize_dryrun (the Hebrew entry was dead)
    "greek_normalize_dryrun": {"phrases": ["never hand-type Greek", "Never hand-type Greek", "SLICED"],
                               "duty": "every Greek run byte-identical to RP or SBLGNT, sliced not typed (E-01)"},
    "web_quotes": {"phrases": ["double curly quotes", "A6-b"],
                   "duty": "the quotation convention and its formula-rendering exemption"},
    "refs_mirror": {"phrases": ["DEF-A4-ARGUED", "ROLE token"],
                    "duty": "one entry per argued citation, with a role token"},
    "mark_symmetry": {"phrases": ["the verse it FOLLOWS", "verse it follows"],
                      "duty": "the mark direction convention"},
    "universals": {"phrases": ["absent from BOTH", "C2-amended"],
                   "duty": "the two-input test for a categorical claim"},
    "ngram7": {"phrases": ["7-gram", "at least 4 distinct formulations"],
               "duty": "the rotation rule that defeats the duplicate-ngram gate"},
    "language_zones": {"out_of_scope": ("Acts is in one language and offset zero between WEB and RP (WEB's 8:37, 15:34 and 24:7 are empty footnote markers; SBLGNT lacks 24:7 and 28:29 and prints the words of 19:41 in its 19:40; each is checked per ref by refs_mirror and role_tokens), so it has no language or "
                                        "numbering-zone author duty (whether Acts needs one is a Fable end-review question; T2 port; the predecessor's three all_of "
                                        "duties do not apply)")},
    "cap_sweep": {"out_of_scope": ("length caps are a property of the SPAN, and no author-wave item may move a "
                                   "seam, so an author cannot affect this check")},
    # REPAIR-2 step 4: clause 6 v2 face qualifiers, verified against verse and span (hard member)
    "role_tokens": {"phrases": ["face qualifier", "seam pair"],
                    "duty": "a verified :near/:far/:interior face qualifier on WARRANT tokens and the seam pair on rivals"},
    # S1-02 (2026-09-30): unfilled template placeholders in any string field (hard member)
    "placeholders": {"phrases": ["placeholder"],
                     "duty": "no unfilled template placeholder (%s, %(x)s, {name}, {0}, {}) in any field of any row"},
}

REPORT = Path(__file__).resolve().parent / "brief_vs_suite.v1.json"


def _selftest():
    """E-67 regression. A foreign brief (passing or failing) and a missing brief must each leave the durable report
    byte-for-byte as it was; a brief inside SP/Acts is the only one that may write it."""
    import os
    import subprocess
    import tempfile
    state = lambda: REPORT.read_bytes() if REPORT.exists() else None  # noqa: E731
    before = state()
    phrases = [g[0] for spec in EXPECTED.values() for g in spec.get("all_of", [spec.get("phrases", [])]) if g]
    cases = [{"case": "own_brief_is_inside_SP_Acts",
              "ok": EZ.resolve() in (EZ / "AUTHOR_WAVE_BRIEF.v1.md").resolve().parents}]
    with tempfile.TemporaryDirectory() as td:
        good, bad = Path(td) / "good.md", Path(td) / "bad.md"
        good.write_bytes(("\n".join(phrases) + "\n").encode("utf-8"))
        bad.write_bytes(b"a brief that names no duty\n")
        cases.append({"case": "temp_brief_is_foreign", "ok": EZ.resolve() not in good.resolve().parents})
        for name, arg, code, needles in (
                ("foreign_pass", good, 0, ['"VERDICT": "PASS"', "report not written"]),
                ("foreign_fail", bad, 1, ['"VERDICT": "FAIL"', "report not written"]),
                ("missing", Path(td) / "absent.md", 1, ["REFUSED: brief not found"])):
            p = subprocess.run([sys.executable, "-B", str(Path(__file__).resolve()), str(arg)], capture_output=True,
                               text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1"))
            out = p.stdout + p.stderr
            cases.append({"case": name, "exit": p.returncode,
                          "ok": p.returncode == code and all(n in out for n in needles)})
    cases.append({"case": "report_bytes_untouched", "ok": state() == before})
    bad_cases = [c["case"] for c in cases if not c["ok"]]
    print(json.dumps({"selftest": "FAIL" if bad_cases else "PASS", "cases": len(cases), "failed": bad_cases},
                     indent=1))
    raise SystemExit(1 if bad_cases else 0)


if sys.argv[1:] == ["--selftest"]:
    _selftest()
if not BRIEF.is_file():
    # E-67: fail closed with a named refusal rather than a traceback
    raise SystemExit("REFUSED: brief not found: %s" % BRIEF)

suite_src = SUITE.read_text(encoding="utf-8")
# the suite's own member list, discovered from its source rather than maintained here
# DISCOVERY READS THE RUNNER'S OWN REGISTRATION LINES. The first pattern matched none of the runner's actual
# '"name": run("tool.py", ...)' lines, so discovery silently fell back to the LAST REPORT on disk - which cannot know a
# member added since it was written. A member installed at REPAIR-2 step 4 would have been invisible to this control.
# K2-D3: run_each registers a member too (greek_normalize_dryrun); the run-only pattern missed it
members = sorted(set(re.findall(r'"(\w+)":\s*run(?:_each)?\(', suite_src))
                 | set(re.findall(r'"(\w+)":\s*(?:res|status|out)', suite_src))
                 | set(re.findall(r'per_check\[["\'](\w+)["\']\]', suite_src))
                 | set(re.findall(r'\bPER_CHECK_ORDER\s*=\s*\[([^\]]*)\]', suite_src)
                       and re.findall(r'"(\w+)"', re.findall(r'\bPER_CHECK_ORDER\s*=\s*\[([^\]]*)\]',
                                                             suite_src)[0]) or []))
if not members:
    # 1Cor (Dan lineage): no fallback. A report on disk cannot know a member added since it was written (the failure the
    # comment above records), so an empty discovery is a refusal, never a silent substitute.
    raise SystemExit("REFUSED: no suite members discovered in %s" % SUITE)

brief = BRIEF.read_text(encoding="utf-8")
rows, failed = [], []
for m in members:
    spec = EXPECTED.get(m)
    if spec is None:
        rows.append({"check": m, "status": "UNMAPPED",
                     "why": "this control has no entry for this suite member, so it cannot say whether the "
                            "brief speaks to it. An unmapped member is a FAILURE, not a pass."})
        failed.append(m)
        continue
    if "out_of_scope" in spec:
        rows.append({"check": m, "status": "OUT OF SCOPE (declared)", "reason": spec["out_of_scope"]})
        continue
    # 1Cor (Dan lineage): a member may carry several duties; every "all_of" group must be spoken to (any phrase of the group)
    groups = spec.get("all_of", [spec.get("phrases", [])])
    hits = [p for g in groups for p in g if p in brief]
    ok = all(any(p in brief for p in g) for g in groups)
    rows.append({"check": m, "status": "DUTY PRESENT" if ok else "DUTY MISSING",
                 "duty": spec["duty"], "matched_phrases": hits,
                 "searched_for": groups})
    if not ok:
        failed.append(m)

out = {
    "schema": "acts_brief_vs_suite.v1",
    "why": ("lineage (Ezek): the Ezekiel author brief was written from the rulings and not checked against "
            "the suite; three checks that were GREEN went red because the brief never named their duty"),
    "brief": {"path": str(BRIEF), "lines": len(brief.splitlines())},
    "suite": {"path": str(SUITE), "members_discovered": len(members), "members": members},
    "results": rows,
    "FAILED": failed,
    "VERDICT": "PASS" if not failed else "FAIL",
    "what_this_cannot_establish": ("that a duty as written is SUFFICIENT - only that the brief speaks to the "
                                   "check at all. It would have caught all three of Ezekiel's regressions, "
                                   "because in each case the brief said nothing whatsoever."),
}
# E-67: only this book's own brief (inside SP/Acts) gets the durable report; any other brief is a smoke run
own = EZ.resolve() in BRIEF.resolve().parents
if own:
    REPORT.write_bytes(json.dumps(out, ensure_ascii=False, indent=1).encode("utf-8"))
w = max(len(r["check"]) for r in rows)
for r in rows:
    print("  %-14s %-*s %s" % (r["status"][:14], w, r["check"],
                               (r.get("duty") or r.get("reason") or r.get("why") or "")[:74]))
print()
print("  report: %s" % (REPORT.name if own else "report not written: the brief is outside SP/Acts"))
print(json.dumps({k: out[k] for k in ("FAILED", "VERDICT")}, indent=1))
raise SystemExit(1 if failed else 0)
