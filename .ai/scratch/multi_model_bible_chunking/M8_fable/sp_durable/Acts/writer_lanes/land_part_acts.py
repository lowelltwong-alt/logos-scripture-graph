"""Land one returned Acts writer part. The tool runs verify_landed_part_acts.py ITSELF and writes the numbers it reads
(E-112 rule 1); a typed check sentence has no way in: --reading is written only under the label READING (a judgement).
Order (decision-trail rule): verify, file the rows in Acts/writer_landed/<part>/ and the lane's records in
Acts/writer_measures/<part>/, then append the landing row. It refuses, and writes nothing, unless the rows are at
--rows-sha (copied from the lane's report), the verification is GREEN, the final message is saved in the lane's folder,
and the pin guard is CLEAR for all seven live books.
Not copied, only named with digests: files over 400000 bytes, and saved output of the original-language layer (it derives
from lexical_substrate, which is never committed).
usage: land_part_acts.py --part W01 --execution N --rows-sha SHA --agent-id ID --tokens N --tools N --ms N --reading FILE"""
import argparse, hashlib, json, os, subprocess, sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BK, SP = HERE.parent, HERE.parents[1]
LANES = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_w")
REC = BK / "acts_writer_attempt_receipts.jsonl"
BOOKS = ("Rev", "Rom", "Heb", "Matt", "Acts", "Mark", "Luke")
LAYER = (b"REPORTED C:TBESG", b"K_A_STRONG", b"K_HEB_STRONG")
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
ap = argparse.ArgumentParser()
for n in ("--part", "--rows-sha", "--agent-id", "--reading"):
    ap.add_argument(n, required=True)
for n in ("--execution", "--tokens", "--tools", "--ms"):
    ap.add_argument(n, required=True, type=int)
ap.add_argument("--record", required=True, help="the harness record of the run (read by part_coverage_acts.py only)")
ap.add_argument("--claims-read", help="FILE: the orchestrator's reading of each place, count and edition statement the script did not confirm")
ap.add_argument("--quotes-read", help="FILE: the orchestrator's reading of each quotation the all-fields check did not find")
ap.add_argument("--dry", action="store_true", help="verify and plan; write nothing but the scratch copy")
a = ap.parse_args()
tag = "" if a.execution == 1 else "_e%d" % a.execution
d = LANES / ("lane_" + a.part + tag)
name = "%s_rows.jsonl" % a.part
rows = (d / name).read_bytes()
landed, kept = BK / "writer_landed" / a.part, BK / "writer_measures" / a.part
msg = [n for n in ("final_message.json", "final_message.md") if (d / n).is_file()]
for bad, why in ((sha(rows) != a.rows_sha, "the rows are %s, not --rows-sha" % sha(rows)), (b"\r" in rows, "CR in the rows"),
                 (len(msg) != 1, "the lane's final message is not saved"), (landed.exists() or kept.exists(), "already filed")):
    if bad:
        sys.exit("REFUSED: " + why)
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
run = lambda *x: subprocess.run([sys.executable, "-X", "utf8", "-B", *map(str, x)], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                encoding="utf-8", env=env, stdin=subprocess.DEVNULL)
work = LANES / ("verify_%s%s_%d" % (a.part, tag, os.getpid()))
r = run(HERE / "verify_landed_part_acts.py", "--part", a.part, "--rows", d / name, "--work", work)
try:
    v = json.loads(r.stdout)
except ValueError:
    sys.exit("REFUSED: the verification gave no verdict: " + r.stderr[-400:])
if v["verdict"] != "GREEN" or r.returncode:
    print(json.dumps(v, ensure_ascii=False, indent=1))
    sys.exit("REFUSED: verification is %s" % v["verdict"])
cov = run(BK / "p0_scripts" / "part_coverage_acts.py", a.record, "--part", a.part)
try:
    cov_j = json.loads(cov.stdout)
except ValueError:
    sys.exit("REFUSED: part_coverage_acts.py gave no result: %s" % cov.stderr[-300:])
if cov.returncode or cov_j["verdict"] != "PASS":
    sys.exit("REFUSED: the writer was not shown its whole part (R48): %s" % cov.stdout.strip()[:900])
v["reading_coverage"] = cov_j
more = {}
for k, tool in (("quotations_every_field", "check_all_quotes_acts.py"), ("paragraph_marks", "check_mark_claims_acts.py"),
                ("church_claims", "check_tradition_claims_acts.py")):
    x = run(BK / "p0_scripts" / tool, d / name)
    if x.returncode not in (0, 1) or not x.stdout.strip():
        sys.exit("REFUSED: %s gave no result: %s" % (tool, x.stderr[-300:]))
    more[k] = {"rc": x.returncode, "output": x.stdout.strip().split("\n")}
x = run(BK / "p0_scripts" / "check_place_claims_acts.py", "--words", BK / "lexical" / "acts_words.v1.jsonl", d / name)
if x.returncode or not x.stdout.strip():
    sys.exit("REFUSED: check_place_claims_acts.py gave no result: %s" % x.stderr[-300:])
more["places_counts_editions"] = {"rc": 0, "output": x.stdout.strip().split("\n")}
if set(json.loads(more["places_counts_editions"]["output"][0])) - {"ok"} and not a.claims_read:
    print("\n".join(more["places_counts_editions"]["output"]))
    sys.exit("REFUSED: statements of place, count or edition to read; read each one and give --claims-read")
if a.claims_read:
    v["place_and_count_statements_as_read_by_the_orchestrator"] = Path(a.claims_read).read_text(encoding="utf-8").strip()
if more["quotations_every_field"]["rc"] and not a.quotes_read:
    print(json.dumps(more, ensure_ascii=False, indent=1))
    sys.exit("REFUSED: a quotation was not found; read each one and give --quotes-read")
v["checks_run_by_the_landing_tool"] = more
if a.quotes_read:
    v["quotations_not_found_as_read_by_the_orchestrator"] = Path(a.quotes_read).read_text(encoding="utf-8").strip()
for b in BOOKS:
    g = run("campaign/_inflight_pin_guard.py", "--book", b, "--target", REC.relative_to(SP).as_posix())
    if g.returncode or json.loads(g.stdout).get("verdict") != "CLEAR":
        sys.exit("REFUSED: pin guard %s on %s" % (b, REC.name))
plan, man = {landed / name: rows}, []
for p in sorted(x for x in d.rglob("*") if x.is_file() and "__pycache__" not in x.parts):
    b = p.read_bytes(); t = b.replace(b"\r\n", b"\n"); rel = p.relative_to(d).as_posix()
    why = "filed in writer_landed" if rel == name else "over 400000 bytes" if len(b) > 400000 else \
        "saved output of the original-language layer" if p.suffix != ".py" and any(x in b for x in LAYER) else None
    m = {"file": rel, "source": str(p), "source_sha256": sha(b), "source_bytes": len(b), "status": "NOT_COPIED" if why else "COPIED"}
    if why:
        m["why"] = why
    else:
        m["sha256"] = sha(t); plan[kept / rel] = t
    man.append(m)
lm = [json.loads(x) for x in REC.read_text(encoding="utf-8").splitlines() if x.strip()]
lm = [x for x in lm if x.get("record_kind") == "launch" and x.get("execution_id") == "acts_writer_%s_a1#e%d" % (a.part, a.execution)]
if len(lm) != 1:
    sys.exit("REFUSED: %d launch rows for this execution" % len(lm))
plan[kept / "launch_message.txt"] = Path(lm[0]["launch_message"]).read_bytes().replace(b"\r\n", b"\n")
plan[kept / "orchestrator_verification.json"] = (json.dumps(v, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
plan[kept / "MANIFEST.v1.jsonl"] = "".join(json.dumps(m, ensure_ascii=False) + "\n" for m in man).encode("utf-8")
if a.dry:
    print(json.dumps({"dry": True, "verification": v, "would_file": len(plan), "named_only": [m["file"] for m in man if m["status"] == "NOT_COPIED"]},
                     ensure_ascii=False, indent=1))
    sys.exit(0)
for p, b in plan.items():
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "xb") as fh:
        fh.write(b)
    if p.read_bytes() != b:
        sys.exit("STOPPED: read-back differs at %s" % p)
att = "acts_writer_%s_a1" % a.part
row = {"schema": "m8_attempt_receipt.v1", "record_kind": "completion", "book": "Acts", "attempt_id": att,
       "amends_execution_id": "%s#e%d" % (att, a.execution), "lane": "writer_" + a.part, "agent_id": a.agent_id, "model_ordered": "claude-opus-5-5",
       "model_actual": "UNAVAILABLE at landing - the notification's usage block names no model; never inferred", "model_actual_tier": "UNAVAILABLE",
       "grader_role": "grader_fallback (OW-25)",
       "outcome": "COMPLETED - %d rows; confidence %s. Verification run by this landing tool on a scratch copy (MEASURED): tiling rc %d, part validator "
                  "%s with %d warnings, suite hard %s, %d English and %d Greek quotations checked, %d not found at the verses they cite. READING "
                  "(the orchestrator's judgement, not a check): %s"
                  % (v["rows"], json.dumps(v["confidence"]), v["check_tiling_rc"], v["validator"], v["warnings"], v["suite_summary"]["hard_status"],
                     v["quotes_checked"]["english"], v["quotes_checked"]["greek"], len(v["quotes_not_found"]),
                     Path(a.reading).read_text(encoding="utf-8").strip()),
       "for_a_reader": v["for_a_reader"], "tool_calls_used": a.tools, "subagent_tokens": a.tokens, "duration_ms": a.ms,
       "outputs": [{"path": (landed / name).relative_to(SP).as_posix(), "sha256": sha(rows)},
                   {"path": (kept / "MANIFEST.v1.jsonl").relative_to(SP).as_posix(), "sha256": sha(plan[kept / "MANIFEST.v1.jsonl"])}]}
rf = LANES / ("landing_%s%s.json" % (a.part, tag))
rf.write_text(json.dumps(row, ensure_ascii=False), encoding="utf-8", newline="\n")
r = run(HERE / "append_landing_row.py", "--row-file", rf, "--expect-before", sha(REC.read_bytes()))
print(json.dumps({"filed": len(plan), "named_only": [m["file"] for m in man if m["status"] == "NOT_COPIED"], "rows_sha256": sha(rows),
                  "row_rc": r.returncode, "row": (r.stdout + r.stderr).strip()[-400:]}, ensure_ascii=False, indent=1))
sys.exit(r.returncode)
