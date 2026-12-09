#!/usr/bin/env python3
"""Build the John S3 review brief (BRIEF_S3.md) and its launch message from BRIEF_S3.template.md.

Ported 2026-11-17 from build_s2_launch.py (scratch john_w/s3). Differences: the rows under review are the FIXUP-2
applied rows; the gate is gate.s2_conditions of the round-2 rulings (10 conditions, (a)-(j)); the receipt extract is
s3; the full-read lists for conditions (b) and (g) are computed here from the pinned bytes (S2-01's list from the
ruling, the FIXUP-2 changed rows by diff, and the rows unchanged across the combined draft, FIXUP-1 and FIXUP-2 outside
S1's and S2's samples) and refused unless they equal the orchestrator's MEASURED counts (51, 56, 89, 6).
Refusals as in S2: __pycache__ under the book, a duplicate ruling id, primaries_may_launch not false, an unfilled
placeholder, another book's name, a blindness string, the execution not named exactly once, a duplicate pin.
usage: build_s3_launch.py [--dry-run]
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
ATTEMPT = "john_fixup2_wave_review_s3_a1"
OUT = SCR / "john_s3"
DELIVERABLE = "john_fixup2_wave_review_S3.json"
WORK = "reviewing applied reading-unit rows against the rulings, the book strategy and the witnesses' bytes"
RULINGS = BK / "review" / "john_controlling_agent_rulings_r2_e1.v1.json"
EXTRACT = BK / "review" / "tool_fixes" / "s3_receipt_extract.v1.json"
S1 = BK / "review" / "john_writer_wave_spot_review_S1.json"
S2 = BK / "review" / "john_fixup_wave_review_S2.json"
COMBINED = BK / "writer" / "draft_rows_combined.jsonl"
FX1 = BK / "fixup" / "draft_rows_fixup1_applied.jsonl"
APPLIED = BK / "fixup" / "draft_rows_fixup2_applied.jsonl"
EXECS = (("W1", "e1", "W1"), ("W2", "e1", "W2"), ("W2", "e2", "W2_e2"), ("W3", "e1", "W3"), ("W4", "e1", "W4"),
         ("W5", "e1", "W5"), ("W6", "e1", "W6"), ("W7", "e1", "W7"), ("W9", "e1", "W9"))
EXPECT = {"s2_01": 51, "fx2_changed": 56, "union_b": 89, "untouched_g": 6, "s1": 76, "s2u": 15}
COPY = "READ; copy to work\\ before running anything on it"
RUN_JSON = "RUN on a private copy in OUT\\work only (it prints JSON; its selftest may write temp files under TEMP)"
RO = "READ ONLY (run as a script it writes under SP)"
S3_PINS = [
    ("John/fixup/draft_rows_fixup2_applied.jsonl", COPY, "THE ROWS UNDER REVIEW: the FIXUP-2 applied rows"),
    ("John/fixup/draft_rows_fixup2_applied.manifest.json", "READ",
     "the FIXUP-2 apply manifest: source rows, the execution each part was applied from, each part's landed rows, the "
     "diff by part, the validator run for all nine parts and the checks on the orchestrator's scratch copy; a claim"),
    ("John/fixup/draft_rows_fixup1_applied.jsonl", COPY, "the rows before FIXUP-2 (the FIXUP-1 applied rows)"),
    ("John/fixup/draft_rows_fixup1_applied.manifest.json", "READ", "the FIXUP-1 apply manifest; a claim"),
    ("John/writer/draft_rows_combined.jsonl", COPY,
     "the rows before FIXUP-1 (the installed combined writer draft), for condition (g)'s eligibility"),
    ("John/review/john_controlling_agent_rulings_r2_e1.v1.json", "READ whole",
     "the round-2 rulings: every ruling, the unresolved uncertainty, the corpus-wide orders CWO-JOHN-04/-05/-06 and "
     "the gate"),
    ("John/review/john_controlling_agent_rulings_r1_e1.v1.json", "READ (rulings, corpus_wide_orders, gate)",
     "the round-1 rulings, which stand"),
    ("John/review/tool_fixes/s3_receipt_extract.v1.json", "READ",
     "whitelisted fields of review receipts rows 35-58 (TF-4, TF-5, the TF-5 coverage report, the gate flip, the "
     "FIXUP-2 launches with each licence map inlined, TF-6, the FIXUP-2 completions and the post-FIXUP-2 coverage "
     "report) and the orchestrator's digest classes; a claim to test"),
    ("John/review/cwo_john_tf5_sweep_report.v1.json", "READ",
     "the TF-5 coverage report on the FIXUP-1 applied rows with every hit's disposition; a claim to test"),
    ("John/fixup/fx2/triage_baseline_fixup1_applied.v1.json", "READ",
     "the frozen triage baseline and classified sweep hits the lander compares with (padded ids); a claim"),
    ("John/review/cwo_sweep_john.py", "RUN on a private copy; redirect its standard output to a file under OUT\\work",
     "the CWO sweep as TF-5 installed it (01-06 and cor)"),
    ("John/review/cwo_sweep_john.py.pre_649b6c84a7ea", "RUN on a private copy; redirect its standard output to a file "
     "under OUT\\work", "the CWO sweep before TF-5"),
    ("John/tools/check_register.py.pre_a2aa386f3752", RUN_JSON, "check_register before TF-4"),
    ("John/fixup/fx2/fx2_licence.py", "IMPORT from your own scripts only",
     "the FIXUP-2 licence map (licence(), part_licence() and the span helpers) the lander's diff gate reads"),
    ("John/fixup/fx2/land_fixup2.py", RO, "the FIXUP-2 lander as TF-6 installed it"),
    ("John/fixup/fx2/land_fixup2.py.pre_e114f4fa2acf", RO, "the FIXUP-2 lander before TF-6"),
    ("John/fixup/fx2/fixtures_fx2.py", "RUN with SCRATCH_DIR a new directory under OUT\\work",
     "the FIXUP-2 licence and lander fixtures as TF-6 installed them"),
    ("John/fixup/fx2/fixtures_fx2.py.pre_102722afce6b", "READ", "the fixtures before TF-6"),
    ("John/fixup/fx2/make_baseline.py", RO, "the builder of the triage baseline"),
] + [x for p, e, d in EXECS for x in (
    ("John/fixup/FIXUP2_BRIEF_%s.md" % d, "READ",
     "the orchestrator's FIXUP-2 brief for part %s, execution %s" % (p, e[1:])),
    ("John/fixup/landed2/%s_%s/fixup2_%s_rows.jsonl" % (p, e, p), "READ",
     "part %s's landed FIXUP-2 rows, execution %s" % (p, e[1:])),
    ("John/fixup/landed2/%s_%s/fixup2_%s_changes.json" % (p, e, p), "READ",
     "part %s's change record, execution %s (author's report; a claim to test)" % (p, e[1:])))] + [
    ("campaign/eol_digest_corrections.v1.jsonl", "READ", "the E-73 line-ending digest corrections"),
]
RUN_HERE = {"John/tools/ngram7.py": ("RUN on a private copy in OUT\\work only (it writes nothing)", "the 7-gram check"),
            "John/tools/check_register.py": (RUN_JSON, "the register checker as TF-4 installed it"),
            "John/tools/check_universals.py": (RUN_JSON, "the universals checker")}
BLIND = ("john_w\\lane_", "john_w/lane_", "final_FX1_", "final_FX2_", "john_fx1\\", "john_fx1/", "john_fx2\\",
         "john_fx2/", "allowed_W", "john_s1\\", "john_s1/", "john_s2\\", "john_s2/", "john_fixup_wave_review_S2",
         "john_writer_wave_spot_review_S1", "m8recon", "fx2land")


def jl(p):
    return {r["decision_id"]: r for r in (json.loads(x) for x in p.read_text(encoding="utf-8").splitlines() if x.strip())}


def order(ids):
    return sorted(ids, key=lambda i: (i.split("-")[0], int(i.split("-")[1])))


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
    if len(cond) != 10 or [c[:4] for c in cond] != ["(%s) " % k for k in "abcdefghij"]:
        raise SystemExit("REFUSED: expected 10 s2_conditions labelled (a)-(j)")
    ext = json.loads(EXTRACT.read_text(encoding="utf-8"))
    om = ext["orchestrator_measured"]
    counts = "%d pairs: %s" % (om["pairs"], ", ".join("%d %s" % (v, k) for k, v in sorted(om["counts"].items())))
    # The full-read sets, from the pinned bytes.
    s201 = [o for o in [r for r in rul["rulings"] if r["id"] == "S2-01"][0]["orders"] if o["to"] == "s3"]
    if len(s201) != 1:
        raise SystemExit("REFUSED: S2-01 needs exactly one order to s3")
    s201 = order(set(s201[0]["exact_spans"]))
    comb, fx1, fx2 = jl(COMBINED), jl(FX1), jl(APPLIED)
    if not (set(comb) == set(fx1) == set(fx2)):
        raise SystemExit("REFUSED: the three row files do not hold the same decision ids")
    if set(s201) - set(fx2):
        raise SystemExit("REFUSED: S2-01 names rows not in the applied rows: %r" % sorted(set(s201) - set(fx2)))
    changed2 = order(i for i in fx2 if fx2[i] != fx1[i])
    union_b = order(set(s201) | set(changed2))
    s1 = [r["row"] for r in json.loads(S1.read_text(encoding="utf-8"))["row_sample"]["rows"]]
    s2u = [r["row"] for r in json.loads(S2.read_text(encoding="utf-8"))["untouched_sample"]["rows"]]
    untouched = order(i for i in fx2 if comb[i] == fx1[i] == fx2[i] and i not in set(s1) | set(s2u))
    got = {"s2_01": len(s201), "fx2_changed": len(changed2), "union_b": len(union_b), "untouched_g": len(untouched),
           "s1": len(set(s1)), "s2u": len(set(s2u))}
    if got != EXPECT:
        raise SystemExit("REFUSED: the read sets differ from the MEASURED counts: %r != %r" % (got, EXPECT))
    rows_n = len(fx2)
    pins = S3_PINS + [(r, *RUN_HERE[r]) if r in RUN_HERE else (r, u, w) for r, u, w in WRITER_PINS]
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
    tpl = (HERE / "BRIEF_S3.template.md").read_text(encoding="utf-8")
    fill = {"{{SP}}": str(SP), "{{OUT}}": str(OUT), "{{PINS}}": "\n".join(rows + uses), "{{ATTEMPT}}": ATTEMPT,
            "{{EXECUTION}}": ATTEMPT + "#e1", "{{DELIVERABLE}}": DELIVERABLE, "{{ROWS_N}}": str(rows_n),
            "{{GATE}}": "\n".join("- %s" % c for c in cond),
            "{{N_RULINGS}}": str(len(ids)), "{{RULING_IDS}}": ", ".join(ids),
            "{{N_UNRES}}": str(len(rul.get("unresolved_uncertainty", []))),
            "{{N_CWO}}": str(len(rul.get("corpus_wide_orders", []))), "{{EXTRACT_COUNTS}}": counts,
            "{{N_READ}}": str(len(union_b) + len(untouched)),
            "{{S201_N}}": str(len(s201)), "{{S201_ROWS}}": ", ".join(s201),
            "{{FX2_N}}": str(len(changed2)), "{{FX2_ROWS}}": ", ".join(changed2), "{{B_N}}": str(len(union_b)),
            "{{G_N}}": str(len(untouched)), "{{G_ROWS}}": ", ".join(untouched),
            "{{S1_N}}": str(len(s1)), "{{S1_SAMPLE}}": ", ".join(s1),
            "{{S2U_N}}": str(len(s2u)), "{{S2U_ROWS}}": ", ".join(s2u),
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
    if "\r" in body:
        raise SystemExit("REFUSED: CR in the rendered brief")
    brief = HERE / "BRIEF_S3.md"
    if args.dry_run:
        dry = SCR / "dry_review" / brief.name
        dry.parent.mkdir(parents=True, exist_ok=True)
        dry.write_bytes(body.encode("utf-8"))
        print(json.dumps({"dry_run": str(dry), "sha256": sha(body.encode("utf-8")), "pins": len(pins),
                          "rows": rows_n, "rulings": len(ids), "conditions": len(cond), "extract": counts,
                          "sets": got, "untouched_g": untouched}, ensure_ascii=False, indent=1))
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
    mfile = SCR / "john_review_msgs" / "launch_message_S3.txt"
    mfile.parent.mkdir(parents=True, exist_ok=True)
    write_once(mfile, msg.encode("utf-8"))
    (OUT / "work").mkdir(parents=True, exist_ok=True)
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "John", "--message", str(mfile))
    print(json.dumps({"lane": "S3", "attempt": ATTEMPT, "brief": brief.name, "brief_sha256": bsha, "pins": len(pins),
                      "message": str(mfile), "message_sha256": sha(mfile.read_bytes()),
                      "brief_pin_check": json.loads(pc.stdout)["verdict"],
                      "launch_message_check": json.loads(lm.stdout)["verdict"],
                      "launch_message_gaps": json.loads(lm.stdout)["gaps"]}, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
