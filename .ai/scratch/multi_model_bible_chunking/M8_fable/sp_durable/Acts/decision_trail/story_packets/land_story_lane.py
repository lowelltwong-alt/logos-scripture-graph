"""Land one Acts story-writer execution (SW1..SW5; made from fix_pass/tools/land_fix_lane.py by mk_land_story.py): save its final message from its own record, measure the model from that record, file the named files create-only
under Acts/<DEST>/ through the guarded installer, compose the landing row (m8_attempt_receipt.v1, record_kind completion) and append it with
writer_lanes/append_landing_row.py. --dry does everything except the install and the append, and prints the row.
usage, from sp_durable: land_story_lane.py --lane SW1 --execution 1 --agent ID --tokens N --tools N --ms N --outcome-file F --dest decision_trail/stories/SW1
                         --stage DIR [--reading-file F] [--file SRC=NAME ...] [--dry]"""
import argparse, collections, hashlib, json, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
SP = Path.cwd(); assert (SP / "Acts" / "acts_writer_attempt_receipts.jsonl").is_file(), "run from sp_durable"
T = Path("C:/Users/lowel/.claude/projects/C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View/d5525f7d-bc7a-4fa9-a10d-7e8b84b4ec37/subagents")
FINAL_TWO = Path("C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_p0/blind/final_two.py")
ap = argparse.ArgumentParser()
for k in ("--lane", "--agent", "--outcome-file", "--dest", "--stage"): ap.add_argument(k, required=True)
for k in ("--execution", "--tokens", "--tools", "--ms"): ap.add_argument(k, required=True, type=int)
ap.add_argument("--reading-file"); ap.add_argument("--file", action="append", default=[]); ap.add_argument("--dry", action="store_true")
a = ap.parse_args(); assert a.lane in ("SW1", "SW2", "SW3", "SW4", "SW5"), a.lane
att = "acts_story_%s_a1" % a.lane; eid = "%s#e%d" % (att, a.execution); rec = T / ("agent-%s.jsonl" % a.agent); stage = Path(a.stage); stage.mkdir(parents=True, exist_ok=True)
if not (stage / "final_message.json").exists():
    r = subprocess.run([sys.executable, "-B", str(FINAL_TWO), str(rec), str(stage)], capture_output=True, text=True, encoding="utf-8")
    if r.returncode: sys.exit("REFUSED: final_two failed: " + (r.stderr or r.stdout)[-300:])
models = collections.Counter()
for l in rec.read_text(encoding="utf-8").splitlines():
    if l.strip():
        m = (json.loads(l).get("message") or {}).get("model")
        if m: models[m] += 1
files = [(stage / "final_message_full.txt", "final_message_full.txt"), (stage / "final_message.json", "final_message.json")] + [(Path(s.split("=", 1)[0]), s.split("=", 1)[1]) for s in a.file]
outs, pairs = {}, []
for src, name in files:
    b = src.read_bytes()
    if b"\r" in b or b.startswith(b"\xef\xbb\xbf"): sys.exit("REFUSED: %s holds CR bytes or a BOM" % src)
    rel = "%s/%s" % (a.dest, name); outs[name] = {"path": "Acts/" + rel, "sha256": sha(b), "bytes": len(b)}; pairs += ["--pair", "%s=%s=%s" % (src, rel, sha(b))]
mstr = ", ".join("%s in %d" % kv for kv in models.items())
row = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Acts", "attempt_id": att, "amends_execution_id": eid, "lane": "story_" + a.lane, "agent_id": a.agent,
       "model_ordered": "claude-opus-5-5", "model_actual": "%s of the %d model fields of its own record (MEASURED at landing)" % (mstr, sum(models.values())), "model_actual_tier": "MEASURED",
       "grader_role": "grader_fallback (OW-25)", "outcome": Path(a.outcome_file).read_text(encoding="utf-8").strip(), "outputs": {"files": outs},
       "usage": {"subagent_tokens": a.tokens, "tool_uses": a.tools, "duration_ms": a.ms, "tier": "REPORTED by the completion notice"}}
if a.reading_file: row["reading"] = Path(a.reading_file).read_text(encoding="utf-8").strip()
rowf = stage / ("landing_row_%s_e%d.json" % (a.lane, a.execution)); rowf.write_text(json.dumps(row, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
if a.dry:
    print(json.dumps({"dry": True, "execution": eid, "models": dict(models), "files": {k: v["sha256"][:12] for k, v in outs.items()}, "outcome": row["outcome"][:200]}, ensure_ascii=False)); sys.exit(0)
run = lambda *x: subprocess.run([sys.executable, "-B", *x], cwd=str(SP), capture_output=True, text=True, encoding="utf-8")  # noqa: E731
r = run("Acts/p0_scripts/guarded_install_acts.py", *pairs)
if r.returncode: sys.exit("INSTALL FAILED: " + (r.stdout + r.stderr)[-400:])
print(r.stdout.strip()[-300:])
before = sha((SP / "Acts" / "acts_writer_attempt_receipts.jsonl").read_bytes())
r = run("Acts/writer_lanes/append_landing_row.py", "--row-file", str(rowf), "--expect-before", before)
print((r.stdout + r.stderr).strip()[-400:]); sys.exit(r.returncode)
