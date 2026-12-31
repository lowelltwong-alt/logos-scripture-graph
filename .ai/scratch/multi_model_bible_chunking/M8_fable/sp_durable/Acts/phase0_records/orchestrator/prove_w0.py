"""Orchestrator proof of W0#e2's unproven task-3 steps, in a fresh scratch mirror rooted at M8_fable.

usage: prove_w0.py            (writes only under this file's folder; refuses if the mirror root exists)

1. copy the lane's mirror_f/M8_fable file by file, leaving out the failed W01 brief and message and any writer receipts;
   every copied file outside Acts/writer_lanes must equal the live M8 file byte for byte, or the run stops;
2. place W0#e2's eight deliverables in the mirror's Acts/writer_lanes;
3. harness once; builder --part all --dry-run; real W01 build (pin_check and launch_check must be MATCH);
   receipt launch row; a wrong --expect-before refused; landing row; relaunch dry run e2;
4. the live Acts folder must hold no writer receipts and no writer_lanes folder before and after.
"""
import hashlib, json, os, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCR = HERE.parent
O = SCR / "lane_W0_e2"
SRC = O / "mirror_f" / "M8_fable"
REAL = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable")
MR = HERE / "M8_fable"
MSP = MR / "sp_durable"
WL = MSP / "Acts" / "writer_lanes"
T = HERE / "tmp"
EIGHT = ["_validate_writer_part_acts.py", "_test_validate_writer_part_acts.py", "BRIEF_W.template.md",
         "build_writer_launch.py", "append_launch_row.py", "append_landing_row.py", "gen_receipt_scripts.py",
         "combine_acts_writer.py"]
SKIP = {"sp_durable/Acts/writer_lanes/BRIEF_W01.md", "sp_durable/Acts/writer_lanes/launch_message_W01.txt",
        "sp_durable/Acts/acts_writer_attempt_receipts.jsonl"}
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
R = []


def live_state():
    a = REAL / "sp_durable" / "Acts"
    return {"receipts": (a / "acts_writer_attempt_receipts.jsonl").exists(), "writer_lanes": (a / "writer_lanes").exists()}


def run(step, args, cwd, want_ok=True):
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1", PYTHONIOENCODING="utf-8", TMP=str(T),
               TEMP=str(T), TMPDIR=str(T))
    p = subprocess.run([sys.executable, "-B"] + [str(x) for x in args], cwd=str(cwd), capture_output=True, text=True,
                       encoding="utf-8", env=env)
    ok = (p.returncode == 0) == want_ok
    R.append({"step": step, "rc": p.returncode, "ok": ok, "stdout": p.stdout[-3000:], "stderr": p.stderr[-800:]})
    print("%s %s rc=%d" % ("OK " if ok else "BAD", step, p.returncode))
    return p


def main():
    if MR.exists():
        raise SystemExit("REFUSED: %s exists; this proof runs once on a fresh root" % MR)
    before = live_state()
    if any(before.values()):
        raise SystemExit("REFUSED: the live Acts folder already holds writer files: %s" % before)
    T.mkdir(parents=True, exist_ok=True)
    copied, bad = 0, []
    for root, dirs, files in os.walk(SRC):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for f in files:
            src = Path(root) / f
            rel = src.relative_to(SRC).as_posix()
            if rel in SKIP:
                continue
            b = src.read_bytes()
            if not rel.startswith("sp_durable/Acts/writer_lanes/"):
                live = REAL / rel
                if not live.is_file() or sha(live.read_bytes()) != sha(b):
                    bad.append(rel)
            dst = MR / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_bytes(b)
            copied += 1
    R.append({"step": "mirror_copy", "ok": not bad, "copied": copied, "differs_from_live": bad})
    print("%s mirror_copy copied=%d differs_from_live=%s" % ("OK " if not bad else "BAD", copied, bad))
    if bad:
        return finish(before)
    for n in EIGHT:
        b = (O / n).read_bytes()
        if b"\r" in b:
            raise SystemExit("REFUSED: CR bytes in %s" % n)
        (WL / n).write_bytes(b)
    R.append({"step": "place_eight", "ok": True, "sha256": {n: sha((WL / n).read_bytes()) for n in EIGHT}})
    run("harness", [WL / "_test_validate_writer_part_acts.py", "--validator", WL / "_validate_writer_part_acts.py",
                    "--book-dir", MSP / "Acts", "--out", T / "harness"], cwd=MSP)
    B = WL / "build_writer_launch.py"
    run("builder_dry_run_all", [B, "--part", "all", "--dry-run"], cwd=MSP)
    p = run("builder_real_W01", [B, "--part", "W01"], cwd=MSP)
    w = json.loads(p.stdout) if p.stdout.strip().startswith("{") else {}
    R[-1]["summary"] = {k: w.get(k) for k in ("pin_guard", "pin_check", "launch_check", "pins", "pins_ok",
                                              "brief_sha256", "message_sha256")}
    print("    W01: %s" % json.dumps(R[-1]["summary"]))
    if w.get("pin_check") != "MATCH" or w.get("launch_check") != "MATCH":
        R[-1]["ok"] = False
        return finish(before)
    rec = MSP / "Acts" / "acts_writer_attempt_receipts.jsonl"
    msha = sha((WL / "launch_message_W01.txt").read_bytes())
    run("receipt_launch_row", [WL / "append_launch_row.py", "--part", "W01", "--agent-id", "mirror-test-agent",
                               "--brief-sha", w["brief_sha256"], "--message-sha", msha, "--expect-before", "ABSENT",
                               "--launched-at", "2026-12-10T00:00:00Z"], cwd=MSP)
    row = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Acts",
           "attempt_id": "acts_writer_W01_a1", "amends_execution_id": "acts_writer_W01_a1#e1",
           "outcome": "FAILED_BY_RUNTIME_WATCHDOG mirror-proof fixture row (orchestrator W0 proof; no writer ran)"}
    rf = T / "landing_row_W01.json"
    rf.write_bytes(json.dumps(row).encode("utf-8"))
    run("receipt_landing_wrong_expect_refused", [WL / "append_landing_row.py", "--row-file", rf, "--expect-before",
                                                 "0" * 64], cwd=MSP, want_ok=False)
    run("receipt_landing_row", [WL / "append_landing_row.py", "--row-file", rf, "--expect-before",
                                sha(rec.read_bytes())], cwd=MSP)
    R.append({"step": "receipts_file", "ok": rec.read_text(encoding="utf-8").count("\n") == 2,
              "rows": rec.read_text(encoding="utf-8").count("\n"), "sha256": sha(rec.read_bytes())})
    run("builder_relaunch_dry_run_e2", [B, "--part", "W01", "--execution", "2", "--retry-reason",
                                        "mirror test of the relaunch path", "--dry-run"], cwd=MSP)
    return finish(before)


def finish(before):
    after = live_state()
    R.append({"step": "live_untouched", "ok": after == before, "before": before, "after": after})
    (HERE / "proof_results.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
    failed = [r["step"] for r in R if not r["ok"]]
    print("STEPS %d FAILED %s" % (len(R), failed))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
