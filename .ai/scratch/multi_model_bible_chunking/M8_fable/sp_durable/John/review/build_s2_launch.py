#!/usr/bin/env python3
"""Build the John S2 brief and launch message from BRIEF_S2.template.md, pins MEASURED from disk.

Ported 2026-11-16 from 1Cor/review/build_s2_launch.py (playbook v3: FIXUP-1 applied -> S2 until fit). The gate text,
the ruling ids and the counts are read from the installed rulings, the digest classes from the installed S2 receipt
extract and S1's sampled ids from S1's installed deliverable (row_sample, ruling U-SEAM-EDGES), never typed. The pins
are the S2 inputs (the applied rows and manifest, the combined draft and its report, the rulings, the extract, the CWO
and claims/flags reports, the sweep, the tool-fix fixtures and result, the three pre-fix tool copies, each part's
fix-up brief, landed rows and change record for every execution, the E-73 corrections) plus the writer wave's pins, with
ngram7, check_register and check_universals RUN. The script refuses to overwrite a brief or message that exists and
differs (E-41, E-44), refuses a brief that names another book (E-65), carries a lane path or a lane final message, or
does not name the execution exactly once, refuses when the pin guard is not CLEAR or a __pycache__ sits under the book
directory, then runs _brief_pin_check.py and _launch_message_check.py --book John.

usage: build_s2_launch.py [--dry-run]
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BK = HERE.parent
SP = BK.parent
sys.path.insert(0, str(BK / "writer_lanes"))
sys.path.insert(0, str(BK / "phase0_lanes"))
from build_launch import MESSAGE, write_once, sha, LEDGER, M8, worker_block  # noqa: E402
from build_writer_launch import PINS as WRITER_PINS, OTHER_BOOK  # noqa: E402

SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9"
           r"\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad\john_r")
ATTEMPT = "john_fixup_wave_review_s2_a1"
OUT = SCR / "john_s2"
DELIVERABLE = "john_fixup_wave_review_S2.json"
WORK = "reviewing applied reading-unit rows against the rulings, the book strategy and the witnesses' bytes"
RULINGS = BK / "review" / "john_controlling_agent_rulings_r1_e1.v1.json"
EXTRACT = BK / "review" / "tool_fixes" / "s2_receipt_extract.v1.json"
S1 = BK / "review" / "john_writer_wave_spot_review_S1.json"
APPLIED = BK / "fixup" / "draft_rows_fixup1_applied.jsonl"
EXECS = (("W2", "e1", "W2"), ("W3", "e1", "W3"), ("W4", "e1", "W4"), ("W4", "e2", "W4_e2"), ("W5", "e1", "W5"),
         ("W6", "e1", "W6"), ("W7", "e1", "W7"), ("W8", "e1", "W8"))
COPY = "READ; copy to work\\ before running anything on it"
RUN_JSON = "RUN on a private copy in OUT\\work only (it prints JSON; its --selftest writes temp files under TEMP)"
S2_PINS = [
    ("John/fixup/draft_rows_fixup1_applied.jsonl", COPY, "THE ROWS UNDER REVIEW: the FIXUP-1 applied rows"),
    ("John/fixup/draft_rows_fixup1_applied.manifest.json", "READ",
     "the apply manifest: source rows, the execution each part was applied from, each part's landed rows, the applied "
     "rows and the suite on the orchestrator's scratch copy; a claim to test"),
    ("John/writer/draft_rows_combined.jsonl", COPY, "the rows before FIXUP-1 (the installed combined writer draft)"),
    ("John/writer/draft_rows_combined.report.json", "READ", "the combine report of the rows before FIXUP-1; a claim"),
    ("John/review/john_controlling_agent_rulings_r1_e1.v1.json", "READ whole",
     "the rulings: every ruling, the unresolved uncertainty, the corpus-wide orders and the gate"),
    ("John/review/tool_fixes/s2_receipt_extract.v1.json", "READ",
     "whitelisted fields of review receipts rows 7-28 (tool-fix installs, gate flip, CWO reports, FIXUP-1 launches "
     "with each licence map inlined, FIXUP-1 completions) and the orchestrator's digest classes; a claim to test"),
    ("John/review/cwo_john_baseline_report.v1.json", "READ", "the CWO coverage report on the rows before FIXUP-1"),
    ("John/review/cwo_john_post_fixup1_report.v1.json", "READ",
     "the CWO coverage report on the applied rows; a claim to test"),
    ("John/review/john_claims_flags_per_part.v1.json", "READ",
     "universals and register claims and flags per part in three states; a claim to test"),
    ("John/review/cwo_sweep_john.py", "RUN on a private copy; redirect its standard output to a file under OUT\\work",
     "the CWO-JOHN-01/-02/-03 sweep"),
    ("John/review/tool_fixes/fixtures_tf_john.py", "RUN with --scratch a new directory under OUT\\work and --out under "
     "OUT\\work only", "the TF-1..TF-3 fixtures"),
    ("John/review/tool_fixes/fixtures_tf_john.result.json", "READ", "the recorded fixture result"),
    ("John/tools/check_register.py.pre_a15e558b89e2", RUN_JSON, "check_register before TF-1"),
    ("John/tools/check_universals.py.pre_227c5445e987", RUN_JSON, "check_universals before TF-3"),
    ("John/tools/run_validator_suite.py.pre_59d7db369247", "RUN on a private copy in OUT\\work only (it writes "
     "<copy>.validator_report.json beside its input)", "the suite before TF-2"),
] + [x for p, e, d in EXECS for x in (
    ("John/fixup/FIXUP1_BRIEF_%s.md" % (p if e == "e1" else "%s_%s" % (p, e)), "READ",
     "the orchestrator's FIXUP-1 brief for part %s, execution %s" % (p, e[1:])),
    ("John/fixup/landed1/%s_%s/fixup1_%s_rows.jsonl" % (p, e, p), "READ",
     "part %s's landed FIXUP-1 rows, execution %s" % (p, e[1:])),
    ("John/fixup/landed1/%s_%s/fixup1_%s_changes.json" % (p, e, p), "READ",
     "part %s's change record, execution %s (author's report; a claim to test)" % (p, e[1:])))] + [
    ("campaign/eol_digest_corrections.v1.jsonl", "READ", "the E-73 line-ending digest corrections"),
]
RUN_HERE = {"John/tools/ngram7.py": ("RUN on a private copy in OUT\\work only (it writes nothing)", "the 7-gram check"),
            "John/tools/check_register.py": (RUN_JSON, "the register checker as TF-1 installed it"),
            "John/tools/check_universals.py": (RUN_JSON, "the universals checker as TF-3 installed it")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true", help="write the rendered brief to SCR/dry_review/ only")
    args = ap.parse_args()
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
    ext = json.loads(EXTRACT.read_text(encoding="utf-8"))
    om = ext["orchestrator_measured"]
    counts = "%d pairs: %s" % (om["pairs"], ", ".join("%d %s" % (v, k) for k, v in sorted(om["counts"].items())))
    sample = [r["row"] for r in json.loads(S1.read_text(encoding="utf-8"))["row_sample"]["rows"]]
    if len(sample) != 76 or len(set(sample)) != 76:
        raise SystemExit("REFUSED: S1 row_sample is not 76 unique ids (%d)" % len(sample))
    rows_n = sum(1 for x in APPLIED.read_text(encoding="utf-8").splitlines() if x.strip())
    pins = S2_PINS + [(r, *RUN_HERE[r]) if r in RUN_HERE else (r, u, w) for r, u, w in WRITER_PINS]
    if len({r for r, _, _ in pins}) != len(pins):
        raise SystemExit("REFUSED: a pin is listed twice")
    if set(RUN_HERE) - {r for r, _, _ in WRITER_PINS}:
        raise SystemExit("REFUSED: a RUN_HERE tool is not a writer pin")
    rows = ["| input | sha256 |", "|---|---|"]
    uses = ["", "How you may use each input:", ""]
    for rel, use, what in pins:
        p = (SP / rel).resolve()
        b = p.read_bytes()
        win = "SP\\" + rel.replace("/", "\\")
        rows.append("| `%s` | `%s` |" % (win, sha(b)))
        uses.append("- `%s`: %s. %s." % (win, use, what[0].upper() + what[1:]))
    eff = worker_block(M8)
    tpl = (HERE / "BRIEF_S2.template.md").read_text(encoding="utf-8")
    fill = {"{{SP}}": str(SP), "{{OUT}}": str(OUT), "{{PINS}}": "\n".join(rows + uses), "{{ATTEMPT}}": ATTEMPT,
            "{{EXECUTION}}": ATTEMPT + "#e1", "{{DELIVERABLE}}": DELIVERABLE, "{{ROWS_N}}": str(rows_n),
            "{{GATE}}": "\n".join("%d. %s" % (i, c) for i, c in enumerate(cond, 1)),
            "{{N_RULINGS}}": str(len(ids)), "{{RULING_IDS}}": ", ".join(ids),
            "{{N_UNRES}}": str(len(rul.get("unresolved_uncertainty", []))),
            "{{N_CWO}}": str(len(rul.get("corpus_wide_orders", []))), "{{EXTRACT_COUNTS}}": counts,
            "{{S1_N}}": str(len(sample)), "{{S1_SAMPLE}}": ", ".join(sample),
            "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % OUT}
    body = tpl
    for k, v in fill.items():
        body = body.replace(k, v)
    if "{{" in body:
        raise SystemExit("REFUSED: an unfilled placeholder remains")
    if OTHER_BOOK.search(body):
        raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % OTHER_BOOK.search(body).group(0))
    for bad in ("john_w\\lane_", "john_w/lane_", "final_FX1_", "john_fx1\\", "john_fx1/", "allowed_W", "john_s1\\",
                "john_s1/"):
        if bad in body:
            raise SystemExit("REFUSED: the brief carries %r (blindness)" % bad)
    e1 = "execution `%s#e1`." % ATTEMPT
    if body.count(e1) != 1 or body.count("#e1") != 1:
        raise SystemExit("REFUSED: the brief must name %s#e1 exactly once" % ATTEMPT)
    if len(cond) != 13:
        raise SystemExit("REFUSED: expected 13 s2_conditions, found %d" % len(cond))
    brief = HERE / "BRIEF_S2.md"
    if args.dry_run:
        dry = SCR / "dry_review" / brief.name
        dry.parent.mkdir(parents=True, exist_ok=True)
        dry.write_bytes(body.encode("utf-8"))
        print(json.dumps({"dry_run": str(dry), "sha256": sha(body.encode("utf-8")), "pins": len(pins),
                          "rows": rows_n, "rulings": len(ids), "conditions": len(cond), "extract": counts,
                          "s1_sample": len(sample)}, ensure_ascii=False, indent=1))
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
    mfile = SCR / "john_review_msgs" / "launch_message_S2.txt"
    mfile.parent.mkdir(parents=True, exist_ok=True)
    write_once(mfile, msg.encode("utf-8"))
    (OUT / "work").mkdir(parents=True, exist_ok=True)
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "John", "--message", str(mfile))
    print(json.dumps({"lane": "S2", "attempt": ATTEMPT, "brief": brief.name, "brief_sha256": bsha, "pins": len(pins),
                      "message": str(mfile), "message_sha256": sha(mfile.read_bytes()),
                      "brief_pin_check": json.loads(pc.stdout)["verdict"],
                      "launch_message_check": json.loads(lm.stdout)["verdict"],
                      "launch_message_gaps": json.loads(lm.stdout)["gaps"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
