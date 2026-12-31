"""File a writer execution that stopped without a deliverable: its work folder, final message and run facts go create-only to
SP/Acts/writer_measures/<PART>_e<N>/ with a manifest, and its landing row is written to a row file for append_landing_row.py.
Files byte-equal to one already taken are listed in the manifest, not copied. The pin guard and every write run in this one process.
usage: file_stopped_run_acts.py --part W01 --execution 1 --lane DIR --run-facts FILE --agent-id ID --tokens N --tools N --ms N
       --outcome-file FILE --row-out FILE [--dry]"""
import argparse, hashlib, json, os, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); sys.dont_write_bytecode = True
SP = Path(__file__).resolve().parents[2]
ap = argparse.ArgumentParser(); [ap.add_argument("--" + x, required=True) for x in ("part", "lane", "run-facts", "agent-id", "outcome-file", "row-out")]
[ap.add_argument("--" + x, type=int, required=True) for x in ("execution", "tokens", "tools", "ms")]; ap.add_argument("--dry", action="store_true"); a = ap.parse_args()
sha = lambda b: hashlib.sha256(b).hexdigest()
eid = "acts_writer_%s_a1#e%d" % (a.part, a.execution); lane = Path(a.lane); kept = SP / "Acts/writer_measures" / ("%s_e%d" % (a.part, a.execution))
if (lane / (a.part + "_rows.jsonl")).exists(): sys.exit("REFUSED: the lane has a deliverable; use land_part_acts.py")
if kept.exists(): sys.exit("REFUSED: %s exists" % kept.name)
if not Path(a.outcome_file).read_text(encoding="utf-8").startswith("STOPPED_AT_LANE_HARD_STOP "): sys.exit("REFUSED: outcome")
plan, man, had = {}, [], {}
for f in sorted(p for p in lane.rglob("*") if p.is_file()) + [Path(a.run_facts)]:
    rel = f.relative_to(lane).as_posix() if lane in f.parents else f.name; b = f.read_bytes(); d = sha(b); row = {"file": rel, "source": str(f), "sha256": d, "bytes": len(b)}
    if d in had and len(b): row.update(status="NOT_COPIED", why="the same bytes as " + had[d])
    else: had.setdefault(d, rel); plan[kept / rel] = b; row.update(status="COPIED")
    man.append(row)
plan[kept / "MANIFEST.v1.jsonl"] = "".join(json.dumps(m, ensure_ascii=False) + "\n" for m in man).encode("utf-8")
rep = {"files": len(man), "copied": len(plan) - 1, "bytes": sum(map(len, plan.values())), "into": kept.relative_to(SP).as_posix()}
if a.dry: print(json.dumps(rep)); sys.exit(0)
for book in ("Rev", "Rom", "Heb", "Matt", "Acts", "Mark", "Luke"):
    r = subprocess.run([sys.executable, "-B", str(SP / "campaign/_inflight_pin_guard.py"), "--book", book, "--target", kept.parent.relative_to(SP).as_posix()], capture_output=True, text=True, encoding="utf-8")
    if '"verdict": "CLEAR"' not in r.stdout: sys.exit("REFUSED by the pin guard for %s: %s" % (book, (r.stdout + r.stderr)[-300:]))
for p, b in plan.items():
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "xb") as fh: fh.write(b); fh.flush(); os.fsync(fh.fileno())
    if sha(p.read_bytes()) != sha(b): sys.exit("WRITE CHECK FAILED: %s" % p)
facts = json.loads(Path(a.run_facts).read_text(encoding="utf-8"))
row = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Acts", "attempt_id": eid.split("#")[0], "amends_execution_id": eid, "lane": "writer_" + a.part, "agent_id": a.agent_id,
       "model_ordered": "claude-opus-5-5", "model_actual": "+".join(sorted(facts["model_actual"])), "model_actual_tier": "MEASURED from the harness record", "grader_role": "grader_fallback (OW-25)",
       "outcome": Path(a.outcome_file).read_text(encoding="utf-8").strip(), "tokens": a.tokens, "tool_uses": a.tools, "duration_ms": a.ms,
       "artifacts": [{"path": (kept / "MANIFEST.v1.jsonl").relative_to(SP).as_posix(), "sha256": sha(plan[kept / "MANIFEST.v1.jsonl"])}]}
Path(a.row_out).write_bytes((json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8")); rep["guard"] = "CLEAR x7"; print(json.dumps(rep))
