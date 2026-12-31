"""Task 3 mirror proof driver (lane acts_writer_tooling_w0_a1#e2). Writes ONLY under OUT (this file's directory):
OUT/mirror/M8/{ERROR_PATTERN_LEDGER.v1.md, sp_durable/campaign/grader_models.v1.json,
sp_durable/campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md} (byte-exact copies, digest checked against the W0 brief's
pin table), the generated receipt scripts in OUT, the eight files placed in the mirror's Acts/writer_lanes, fixtures and
scratch under OUT/tmp and OUT/mirror/fixtures, and OUT/task3_results.json. Every program it runs is a mirror copy."""
import hashlib, json, os, shutil, subprocess, sys
from pathlib import Path
O = Path(__file__).resolve().parent
# Run 2: the installed _launch_message_check.py COMMON requires the ledger path to contain "M8_fable\\ERROR_PATTERN_
# LEDGER.v1.md", which a mirror root named M8 can never satisfy; so the mirror is copied, byte-exact, to a root named
# M8_fable (still under OUT) and the builder, receipt and relaunch steps run there. Disclosed in report.json.
MR = O / "mirror_f" / "M8_fable"
shutil.copytree(O / "mirror" / "M8", MR, dirs_exist_ok=True)
MSP = MR / "sp_durable"
WL = MSP / "Acts" / "writer_lanes"
RSP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
T = O / "tmp" / "run2"
T.mkdir(parents=True, exist_ok=True)
ENV = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8", TMP=str(T), TEMP=str(T),
           TMPDIR=str(T))
EIGHT = ["_validate_writer_part_acts.py", "_test_validate_writer_part_acts.py", "BRIEF_W.template.md",
         "build_writer_launch.py", "append_launch_row.py", "append_landing_row.py", "gen_receipt_scripts.py",
         "combine_acts_writer.py"]
R = []
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731


def run(step, args, cwd=MSP, want_ok=True):
    p = subprocess.run([sys.executable, "-B"] + [str(x) for x in args], cwd=str(cwd), capture_output=True, text=True,
                       encoding="utf-8", env=ENV)
    ok = (p.returncode == 0) == want_ok
    R.append({"step": step, "rc": p.returncode, "ok": ok, "stdout": p.stdout[-2500:], "stderr": p.stderr[-700:]})
    print("%s %s rc=%d %s" % ("OK  " if ok else "BAD ", step, p.returncode,
                              (p.stderr.strip().split("\n")[-1] if p.returncode else "")[:300]))
    return p


T.mkdir(exist_ok=True)
brief = (RSP / "Acts" / "phase0_lanes" / "BRIEF_W0_e2.md").read_text(encoding="utf-8")
for src, dst in [(RSP.parent / "ERROR_PATTERN_LEDGER.v1.md", MR / "ERROR_PATTERN_LEDGER.v1.md"),
                 (RSP / "campaign" / "grader_models.v1.json", MSP / "campaign" / "grader_models.v1.json"),
                 (RSP / "campaign" / "REVIEWER_CONTINUATION_CONTRACT.v1.md",
                  MSP / "campaign" / "REVIEWER_CONTINUATION_CONTRACT.v1.md")]:
    b = src.read_bytes()
    assert sha(b) in brief and b"\r" not in b, src
    dst.write_bytes(b)
    assert sha(dst.read_bytes()) == sha(b)
R.append({"step": "mirror_extra_copies", "ok": True, "note": "ledger, grader_models, contract copied byte-exact"})
run("gen_receipt_scripts", [O / "gen_receipt_scripts.py", "--src-dir", RSP / "Rom" / "writer_lanes", "--plan",
                            MSP / "Acts" / "strategy_plan_Acts.json", "--out", O], cwd=O)
for n in EIGHT:
    b = (O / n).read_bytes()
    assert b"\r" not in b, n
    (WL / n).write_bytes(b)
R.append({"step": "place_eight", "ok": True, "sha256": {n: sha((WL / n).read_bytes()) for n in EIGHT}})
B = WL / "build_writer_launch.py"
p = run("builder_1_dry_run_all", [B, "--part", "all", "--dry-run"])
try:
    d = json.loads(p.stdout)
    R[-1]["summary"] = {"parts": len(d), "pins_ok": all(x["pins_ok"] for x in d), "pins": sorted({x["pins"] for x in d}),
                        "unfilled": sum(len(x["unfilled"]) for x in d), "ranges": [x["range"] for x in d],
                        "brief_lines": [x["brief_lines"] for x in d]}
    R[-1]["ok"] = R[-1]["ok"] and len(d) == 12 and R[-1]["summary"]["pins_ok"] and not R[-1]["summary"]["unfilled"]
except ValueError:
    R[-1]["ok"] = False
inj = T / "BRIEF_W.injected_romans.md"
inj.write_bytes((O / "BRIEF_W.template.md").read_bytes() + b"\nCompare Romans 5:12 here.\n")
p = run("builder_2_injected_romans_refused", [B, "--part", "W01", "--dry-run", "--template", inj], want_ok=False)
R[-1]["ok"] = R[-1]["ok"] and "(E-65)" in p.stderr
p = run("builder_3_real_W01", [B, "--part", "W01"])
w = json.loads(p.stdout) if p.stdout.strip().startswith("{") else {}
R[-1]["summary"] = {k: w.get(k) for k in ("pin_guard", "pin_check", "launch_check", "brief_sha256", "message_sha256")}
REC = MSP / "Acts" / "acts_writer_attempt_receipts.jsonl"
if w.get("pin_check") == "MATCH" and w.get("launch_check") == "MATCH":
    msha = sha((WL / "launch_message_W01.txt").read_bytes())
    run("receipt_launch_row", [WL / "append_launch_row.py", "--part", "W01", "--agent-id", "mirror-test-agent",
                               "--brief-sha", w["brief_sha256"], "--message-sha", msha, "--expect-before", "ABSENT",
                               "--launched-at", "2026-12-10T00:00:00Z"])
    row = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Acts",
           "attempt_id": "acts_writer_W01_a1", "amends_execution_id": "acts_writer_W01_a1#e1",
           "outcome": "FAILED_BY_RUNTIME_WATCHDOG mirror-proof fixture row (W0 lane test; no writer ran)"}
    rf = T / "landing_row_W01.json"
    rf.write_bytes(json.dumps(row).encode("utf-8"))
    run("receipt_landing_wrong_expect_refused", [WL / "append_landing_row.py", "--row-file", rf, "--expect-before",
                                                 "0" * 64], want_ok=False)
    run("receipt_landing_row", [WL / "append_landing_row.py", "--row-file", rf, "--expect-before",
                                sha(REC.read_bytes())])
    R.append({"step": "receipts_file", "ok": True, "rows": REC.read_text(encoding="utf-8").count("\n"),
              "sha256": sha(REC.read_bytes())})
    run("builder_4_relaunch_dry_run_e2", [B, "--part", "W01", "--execution", "2", "--retry-reason",
                                          "mirror test of the relaunch path", "--dry-run"])
FX = O / "mirror" / "fixtures"
FX.mkdir(parents=True, exist_ok=True)
exp = []
for part in ("W01", "W02"):
    b = (O / "harness_run2" / ("%s__baseline.jsonl" % part)).read_bytes()
    (FX / ("%s_rows.jsonl" % part)).write_bytes(b)
    exp += ["--expect", "%s=%s" % (part, sha(b))]
C = WL / "combine_acts_writer.py"
run("combine_wrong_digest_refused", [C, "--parts-dir", FX, "--expect", "W01=" + "0" * 64, "--expect", exp[3],
                                     "--out-dir", T / "combined"], want_ok=False)
run("combine_W01_W02", [C, "--parts-dir", FX] + exp + ["--out-dir", T / "combined"])
run("combine_create_only_refused", [C, "--parts-dir", FX] + exp + ["--out-dir", T / "combined"], want_ok=False)
(O / "task3_results_run2.json").write_bytes(json.dumps(R, ensure_ascii=False, indent=1).encode("utf-8"))
print("STEPS %d BAD %d" % (len(R), sum(1 for x in R if not x["ok"])))
