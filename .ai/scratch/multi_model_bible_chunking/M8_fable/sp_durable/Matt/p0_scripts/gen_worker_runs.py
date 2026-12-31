"""Every worker run of Matt, from the three receipt files alone: role, model, and the saved instructions and launch message with their digests (trail standard T8).
Refused if a brief or a launch message is not, byte for byte, the one the launch row recorded, or if a run has not landed.
A launch message kept outside the project is copied to decision_trail/launch_messages/ first (create-only), after its digest is checked.
The orchestrating session is not a worker run and is not listed. usage: gen_worker_runs.py SP OUT.jsonl"""
import hashlib, json, re, sys
from pathlib import Path
SP, OUT = Path(sys.argv[1]), Path(sys.argv[2]); B = SP / "Matt"; sha = lambda b: hashlib.sha256(b).hexdigest(); out, copied = [], 0
ROLE = [(r"_writer_W", "writer"), (r"_reader_S", "blind reader (Sonnet), one sitting"), (r"_reader_J", "blind reader (Sonnet), the two joins between sittings"), (r"_reader_F", "blind reader (Fable), one sitting"), (r"_find_", "find test"),
        (r"_confirm_R", "confirm reader"), (r"_fix_", "fixer"), (r"device_inventory", "inventory of devices"), (r"toolport|toolkit_t4|writer_tooling|lexical_", "tools"), (r"_strategy_a", "strategy author"),
        (r"strategy_check", "strategy checker"), (r"strategy_confirm", "strategy confirm"), (r"toolkit_review", "tool reviewer"), (r"toolkit_confirm", "tool confirm")]
for f in ("phase0", "writer", "review"):
    R = [json.loads(l) for l in (B / ("matt_%s_attempt_receipts.jsonl" % f)).read_text(encoding="utf-8").split("\n") if l.strip()]
    for r in (x for x in R if x["record_kind"] == "launch"):
        e = r["execution_id"]; die = lambda m: sys.exit("gen_worker_runs: REFUSED: %s: %s" % (e, m)); land = [x for x in R if x["record_kind"] == "completion" and x["amends_execution_id"] == e]
        if not land: die("it has not landed")
        role = [n for p, n in ROLE if re.search(p, e)]; brief = r["brief"].replace("\\", "/").split("sp_durable/")[-1]; m = Path(r["launch_message"]); bb, mb = (SP / brief).read_bytes(), m.read_bytes()
        if len(role) != 1: die("role %s" % role)
        if sha(bb) != r["brief_sha256"]: die("the brief is not the one launched")
        if sha(mb) != r["launch_message_sha256"]: die("the launch message is not the one sent")
        if B.resolve() not in m.resolve().parents:
            q = B / "decision_trail/launch_messages" / m.name; q.parent.mkdir(parents=True, exist_ok=True)
            if not q.exists(): q.write_bytes(mb); copied += 1
            if q.read_bytes() != mb: die("another file stands at %s" % q.name)
            m = q
        c = land[-1]; out.append({"run": e, "role": role[0], "model_ordered": r["model"], "model_measured": None, "model_note": "as launched; the model that served the run: " + str(c.get("model_actual") or r.get("model_actual")), "instructions": {"path": "sp_durable/" + brief, "sha256": sha(bb)},
            "launch_message": {"path": "sp_durable/" + m.resolve().relative_to(SP.resolve()).as_posix(), "sha256": sha(mb)}, "agent_id": r["agent_id"], "launched_at": r.get("launched_at") or r.get("recorded_at"), "outcome": re.split(r"[ :;]", str(c.get("outcome")))[0], "landings": len(land)})
t = "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in out)
if re.search(r"AppData|scratchpad", t): sys.exit("REFUSED: a path into a temporary folder")
with open(OUT, "xb") as fh: fh.write(t.encode("utf-8"))
print(len(out), "runs;", copied, "launch messages copied into the project")
