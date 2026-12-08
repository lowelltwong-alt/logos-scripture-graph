#!/usr/bin/env python3
"""Build the John S4 review brief (BRIEF_S4.md) and its launch message from BRIEF_S4.template.md.

Written 2026-11-17 on the model of build_s3_launch.py (scratch john_w/s4). Differences: the rows under review are the
FIXUP-3 applied rows; the gate is gate.s2_conditions of the round-3 rulings (11 entries, entry 0 the "Meaning here"
line, then conditions 1-10); the receipt extract is s4; the full-read lists are computed here from the pinned bytes (the
FIXUP-3 changed rows by diff against the FIXUP-2 applied rows, and GATE-E3's order to s4 for the skeleton rows) and
refused unless they equal the orchestrator's MEASURED counts. The brief is written only through the pin guard and
create-only; the template override is allowed for --dry-run only.
Refusals: __pycache__ under the book, a duplicate ruling id, primaries_may_launch not false, the condition shape, an
unfilled placeholder, another book's name, a blindness string, the execution not named exactly once, a duplicate pin,
a missing S3-06 forbidden form, CR in the brief.
usage: build_s4_launch.py [--dry-run [--template PATH]]
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
BK = SP / "John"
HERE = BK / "review"
sys.path.insert(0, str(BK / "writer_lanes"))
sys.path.insert(0, str(BK / "phase0_lanes"))
from build_launch import MESSAGE, write_once, sha, LEDGER, M8, worker_block  # noqa: E402
from build_writer_launch import PINS as WRITER_PINS, OTHER_BOOK  # noqa: E402

SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9"
           r"\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r")
ATTEMPT = "john_fixup3_wave_review_s4_a1"
OUT = SCR / "john_s4"
DELIVERABLE = "john_fixup3_wave_review_S4.json"
WORK = "reviewing applied reading-unit rows against the rulings, the book strategy and the witnesses' bytes"
RULINGS = BK / "review" / "john_controlling_agent_rulings_r3_e1.v1.json"
EXTRACT = BK / "review" / "tool_fixes" / "s4_receipt_extract.v1.json"
FX2 = BK / "fixup" / "draft_rows_fixup2_applied.jsonl"
APPLIED = BK / "fixup" / "draft_rows_fixup3_applied.jsonl"
EXECS = (("W2", "e1", "W2"), ("W4", "e1", "W4"), ("W5", "e1", "W5"), ("W6", "e1", "W6"), ("W7", "e1", "W7"),
         ("W8", "e1", "W8"), ("W8", "e2", "W8_e2"))
EXPECT = {"fx3_changed": 53, "fx3_fields": 64, "skeleton": 5, "sk_extra": 2, "read": 55}
FORBIDDEN_FORMS = ("ls, dir, Get-ChildItem, find, any shell wildcard, the Glob tool, Test-Path, test -e, "
                   "os.path.exists or isfile, and wc, tail or head used as an existence probe")
COPY = "READ; copy to work\\ before running anything on it"
RUN_JSON = "RUN on a private copy in OUT\\work only (it prints JSON; its selftest may write temp files under TEMP)"
RUN_SWEEP = "RUN on a private copy; redirect its standard output to a file under OUT\\work"
RO = "READ ONLY (run as a script it writes under SP)"
S4_PINS = [
    ("John/fixup/draft_rows_fixup3_applied.jsonl", COPY, "THE ROWS UNDER REVIEW: the FIXUP-3 applied rows"),
    ("John/fixup/draft_rows_fixup3_applied.manifest.json", "READ",
     "the FIXUP-3 apply manifest: source rows, the execution each part was applied from, each part's changes, the "
     "diff by part, the validator runs for all nine parts, the maintainer notice and the checks on the orchestrator's "
     "scratch copy; a claim"),
    ("John/fixup/draft_rows_fixup2_applied.jsonl", COPY, "the rows before FIXUP-3 (the FIXUP-2 applied rows)"),
    ("John/fixup/draft_rows_fixup2_applied.manifest.json", "READ", "the FIXUP-2 apply manifest; a claim"),
    ("John/review/john_controlling_agent_rulings_r3_e1.v1.json", "READ whole",
     "the round-3 rulings: every ruling, the unresolved uncertainty, the corpus-wide orders CWO-JOHN-07/-08, the "
     "items routed to fable_end_review and the gate"),
    ("John/review/john_controlling_agent_rulings_r2_e1.v1.json", "READ (rulings, corpus_wide_orders, gate)",
     "the round-2 rulings, which stand"),
    ("John/review/john_controlling_agent_rulings_r1_e1.v1.json", "READ (rulings, corpus_wide_orders, gate)",
     "the round-1 rulings, which stand"),
    ("John/review/tool_fixes/s4_receipt_extract.v1.json", "READ",
     "whitelisted fields of review receipts rows 66-84 (TF-7, the TF-7 coverage report, TF-8, the gate flip, the "
     "FIXUP-3 launches with each licence map inlined, the FIXUP-3 completions and the post-FIXUP-3 coverage report) "
     "and the orchestrator's digest classes; a claim to test"),
    ("John/review/cwo_john_tf7_sweep_report.v2.json", "READ",
     "the TF-7 coverage report on the FIXUP-2 applied rows with every hit's disposition; a claim to test"),
    ("John/review/tool_fixes/cwo_sweep_tf7_selftest.result.json", "READ",
     "the TF-7 selftest result recorded at install; a claim to test"),
    ("John/fixup/fx3/triage_baseline_fixup2_applied.v1.json", "READ",
     "the frozen triage baseline and classified sweep hits the FIXUP-3 lander compares with (padded ids); a claim"),
    ("John/review/cwo_sweep_john.py", RUN_SWEEP, "the CWO sweep as TF-7 installed it (01-08 and cor)"),
    ("John/review/cwo_sweep_john.py.pre_5754bf2e528b", RUN_SWEEP, "the CWO sweep before TF-7"),
    ("John/fixup/fx3/fx3_licence.py", "IMPORT from your own scripts only",
     "the FIXUP-3 licence map, the span helpers and field_digest, which the lander's diff gate reads"),
    ("John/fixup/fx3/land_fixup3.py", RO, "the FIXUP-3 lander as TF-8 installed it"),
    ("John/fixup/fx3/fixtures_fx3.py", "RUN with SCRATCH_DIR a new directory under OUT\\work",
     "the FIXUP-3 licence and lander fixtures as TF-8 installed them"),
    ("John/fixup/fx3/fixtures_fx3.result.json", "READ", "the fixtures result recorded at install; a claim to test"),
    ("John/fixup/fx3/make_baseline3.py", RO, "the builder of the FIXUP-3 triage baseline"),
    ("John/fixup/fx3/build_fixup3.py", RO, "the builder of the FIXUP-3 briefs and licence maps"),
] + [x for p, e, d in EXECS for x in (
    ("John/fixup/FIXUP3_BRIEF_%s.md" % d, "READ",
     "the orchestrator's FIXUP-3 brief for part %s, execution %s" % (p, e[1:])),
    ("John/fixup/landed3/%s_%s/fixup3_%s_rows.jsonl" % (p, e, p), "READ",
     "part %s's landed FIXUP-3 rows, execution %s" % (p, e[1:])),
    ("John/fixup/landed3/%s_%s/fixup3_%s_changes.json" % (p, e, p), "READ",
     "part %s's change record, execution %s (author's report; a claim to test)" % (p, e[1:])),
    ("John/fixup/landed3/%s_%s/fixup3_%s_field_digests.lander.json" % (p, e, p), "READ",
     "part %s's whole-field digest table written by the lander, execution %s; a claim to test" % (p, e[1:])))] + [
    ("campaign/eol_digest_corrections.v1.jsonl", "READ", "the E-73 line-ending digest corrections"),
]
RUN_HERE = {"John/tools/ngram7.py": ("RUN on a private copy in OUT\\work only (it writes nothing)", "the 7-gram check"),
            "John/tools/check_register.py": (RUN_JSON, "the register checker as installed"),
            "John/tools/check_universals.py": (RUN_JSON, "the universals checker")}
BLIND = ("john_w\\lane_", "john_w/lane_", "final_FX1_", "final_FX2_", "final_FX3_", "john_fx1\\", "john_fx1/",
         "john_fx2\\", "john_fx2/", "john_fx3\\", "john_fx3/", "allowed_W", "john_s1\\", "john_s1/", "john_s2\\",
         "john_s2/", "john_s3\\", "john_s3/", "john_fixup_wave_review_S2", "john_writer_wave_spot_review_S1",
         "john_fixup2_wave_review_S3", "m8recon", "fx2land", "fx3land")


def jl(p):
    return {r["decision_id"]: r for r in (json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip())}


def order(ids):
    return sorted(ids, key=lambda i: (i.split("-")[0], int(i.split("-")[1])))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="write the rendered brief to SCR/dry_review/ only")
    ap.add_argument("--template", help="dry run only: render this template instead of the installed one")
    args = ap.parse_args()
    if args.template and not args.dry_run:
        raise SystemExit("REFUSED: --template is allowed with --dry-run only")
    caches = sorted(str(p.relative_to(SP)) for p in BK.rglob("__pycache__"))
    if caches:
        raise SystemExit("REFUSED: __pycache__ under the book directory: %r" % caches)
    rul = json.loads(RULINGS.read_text(encoding="utf-8"))
    ids = [r.get("id") for r in rul["rulings"]]
    if not all(isinstance(i, str) and i for i in ids) or len(set(ids)) != len(ids):
        raise SystemExit("REFUSED: every ruling needs a unique id")
    cond = rul["gate"]["s2_conditions"]
    if rul["gate"].get("primaries_may_launch") is not False:
        raise SystemExit("REFUSED: gate.primaries_may_launch is not false")
    if len(cond) != 11 or not cond[0].startswith("Meaning here"):
        raise SystemExit("REFUSED: expected 11 s2_conditions, entry 0 the 'Meaning here' line")
    ext = json.loads(EXTRACT.read_text(encoding="utf-8"))
    om = ext["orchestrator_measured"]
    counts = "%d pairs: %s" % (om["pairs"], ", ".join("%d %s" % (v, k) for k, v in sorted(om["counts"].items())))
    # The full-read sets, from the pinned bytes.
    ge3 = [r for r in rul["rulings"] if r["id"] == "GATE-E3"]
    if len(ge3) != 1:
        raise SystemExit("REFUSED: exactly one GATE-E3 ruling expected")
    to_s4 = [o for o in ge3[0]["orders"] if o["to"] == "s4"]
    if len(to_s4) != 1:
        raise SystemExit("REFUSED: GATE-E3 needs exactly one order to s4")
    sk = order(set(to_s4[0]["exact_spans"]))
    fx2, fx3 = jl(FX2), jl(APPLIED)
    if set(fx2) != set(fx3):
        raise SystemExit("REFUSED: the two row files do not hold the same decision ids")
    if set(sk) - set(fx3):
        raise SystemExit("REFUSED: GATE-E3 names rows not in the applied rows: %r" % sorted(set(sk) - set(fx3)))
    changed = order(i for i in fx3 if fx3[i] != fx2[i])
    fields = sum(1 for i in changed for k in set(fx2[i]) | set(fx3[i]) if fx2[i].get(k) != fx3[i].get(k))
    sk_extra = order(set(sk) - set(changed))
    read = order(set(changed) | set(sk))
    got = {"fx3_changed": len(changed), "fx3_fields": fields, "skeleton": len(sk), "sk_extra": len(sk_extra),
           "read": len(read)}
    if got != EXPECT:
        raise SystemExit("REFUSED: the read sets differ from the MEASURED counts: %r != %r" % (got, EXPECT))
    rows_n = len(fx3)
    pins = S4_PINS + [(r, *RUN_HERE[r]) if r in RUN_HERE else (r, u, w) for r, u, w in WRITER_PINS]
    if len({r for r, _, _ in pins}) != len(pins):
        raise SystemExit("REFUSED: a pin is listed twice")
    if set(RUN_HERE) - {r for r, _, _ in WRITER_PINS}:
        raise SystemExit("REFUSED: a RUN_HERE tool is not a writer pin")
    rows = ["| input | sha256 |", "|---|---|"]
    uses = ["", "How you may use each input:", ""]
    for rel, use, what in pins:
        b = (SP / rel).resolve().read_bytes()
        win = "SP\\" + rel.replace("/", "\\")
        rows.append("| `%s` | `%s` |" % (win, sha(b)))
        uses.append("- `%s`: %s. %s." % (win, use, what[0].upper() + what[1:]))
    eff = worker_block(M8)
    tpl_path = Path(args.template) if args.template else HERE / "BRIEF_S4.template.md"
    tpl = tpl_path.read_text(encoding="utf-8")
    fill = {"{{SP}}": str(SP), "{{OUT}}": str(OUT), "{{PINS}}": "\n".join(rows + uses), "{{ATTEMPT}}": ATTEMPT,
            "{{EXECUTION}}": ATTEMPT + "#e1", "{{DELIVERABLE}}": DELIVERABLE, "{{ROWS_N}}": str(rows_n),
            "{{GATE}}": "\n".join("- **%d.** %s" % (n, c) for n, c in enumerate(cond)),
            "{{N_RULINGS}}": str(len(ids)), "{{RULING_IDS}}": ", ".join(ids),
            "{{N_UNRES}}": str(len(rul.get("unresolved_uncertainty", []))),
            "{{N_CWO}}": str(len(rul.get("corpus_wide_orders", []))), "{{EXTRACT_COUNTS}}": counts,
            "{{N_READ}}": str(len(read)), "{{FX3_N}}": str(len(changed)), "{{FX3_FIELDS}}": str(fields),
            "{{FX3_ROWS}}": ", ".join(changed), "{{SK_ROWS}}": ", ".join(sk),
            "{{SK_EXTRA}}": ", ".join(sk_extra),
            "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % OUT}
    body = tpl
    for k, v in fill.items():
        body = body.replace(k, v)
    if "{{" in body:
        raise SystemExit("REFUSED: an unfilled placeholder remains")
    if OTHER_BOOK.search(body):
        raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % OTHER_BOOK.search(body).group(0))
    for bad in BLIND:
        if bad in body:
            raise SystemExit("REFUSED: the brief carries %r (blindness)" % bad)
    e1 = "execution `%s#e1`." % ATTEMPT
    if body.count(e1) != 1 or body.count("#e1") != 1:
        raise SystemExit("REFUSED: the brief must name %s#e1 exactly once" % ATTEMPT)
    flat = " ".join(body.split())  # the template wraps lines; compare with whitespace runs collapsed
    if FORBIDDEN_FORMS not in flat or "Write OUT\\work\\cursor_brief.json before any other step." not in flat:
        raise SystemExit("REFUSED: the S3-06 cursor-first order or the forbidden-forms list is not verbatim")
    if "\r" in body:
        raise SystemExit("REFUSED: CR in the rendered brief")
    brief = HERE / "BRIEF_S4.md"
    if args.dry_run:
        dry = SCR / "dry_review" / brief.name
        dry.parent.mkdir(parents=True, exist_ok=True)
        dry.write_bytes(body.encode("utf-8"))
        print(json.dumps({"dry_run": str(dry), "sha256": sha(body.encode("utf-8")), "pins": len(pins),
                          "rows": rows_n, "rulings": len(ids), "conditions": len(cond), "extract": counts,
                          "sets": got, "sk_extra": sk_extra, "bytes": len(body.encode("utf-8"))},
                         ensure_ascii=False, indent=1))
        return 0
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    run = lambda *a: subprocess.run([sys.executable, "-B", *a], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                    encoding="utf-8", env=env)
    g = run("campaign/_inflight_pin_guard.py", "--book", "John", "--target", "John/review/" + brief.name)
    if json.loads(g.stdout).get("verdict") != "CLEAR":
        raise SystemExit("REFUSED: the pin guard is not CLEAR on %s" % brief.name)
    write_once(brief, body.encode("utf-8"))
    bsha = sha(brief.read_bytes())
    msg = MESSAGE.format(ledger=str(LEDGER), brief=str(brief), sha=bsha, work=WORK, efficiency=eff, out=str(OUT))
    mfile = SCR / "john_review_msgs" / "launch_message_S4.txt"
    mfile.parent.mkdir(parents=True, exist_ok=True)
    write_once(mfile, msg.encode("utf-8"))
    (OUT / "work").mkdir(parents=True, exist_ok=True)
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "John", "--message", str(mfile))
    print(json.dumps({"lane": "S4", "attempt": ATTEMPT, "brief": brief.name, "brief_sha256": bsha, "pins": len(pins),
                      "message": str(mfile), "message_sha256": sha(mfile.read_bytes()),
                      "brief_pin_check": json.loads(pc.stdout)["verdict"],
                      "launch_message_check": json.loads(lm.stdout)["verdict"],
                      "launch_message_gaps": json.loads(lm.stdout)["gaps"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
