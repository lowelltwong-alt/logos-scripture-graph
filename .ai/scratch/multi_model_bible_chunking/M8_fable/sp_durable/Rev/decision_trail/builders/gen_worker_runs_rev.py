"""gen_worker_runs_rev.py REGISTER OUT: the standard's worker record (T8), one line per run, from the worker register.
Each saved text is hashed again here: a file that no longer holds the bytes of the launch is looked for among its earlier copies (.pre_*, .unlaunched_*), else the line says so."""
import collections, hashlib, json, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest(); gaps = []
PH = {"phase0": "preparation", "writer": "first writing", "review": "review and close"}
def saved(run, what, path, want):
    if path and path != "UNAVAILABLE":
        f = SP / path
        for x in [f] + sorted(f.parent.glob(f.name + ".*")):
            if x.is_file() and sha(x) == want: return {"path": x.relative_to(SP).as_posix(), "sha256": want}
    gaps.append((run, what, path, str(want)[:12])); return {"path": None, "sha256": want, "note": "the bytes of the launch are not saved in the project"}
out = []
for r in map(json.loads, Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()):
    out.append({"run": r["run"], "phase": PH.get(r["stage"], r["stage"]), "lane": r["lane"], "role": r["role"], "model_ordered": r["model_ordered"], "model_measured": r["model_measured"], "effort_recorded": r["effort_recorded"], "launched_at": r["launched_at"],
        "instructions": saved(r["run"], "instructions", r["instructions"], r["instructions_sha256"]), "launch_message": saved(r["run"], "launch_message", r["launch_message"], r["launch_message_sha256"]), "outputs": r["installed_outputs"], "output_tokens_measured": r["output_tokens_measured"], "completed": bool(r["installed_outputs"]) and r["installed_outputs"] != "UNAVAILABLE"})
LAND = collections.defaultdict(list); NOFILE = collections.Counter()                 # what each run delivered, from its landing receipt, at the durable copy with the same bytes
M = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8")); _d = "path"
for o in M["outputs"]:
    q = o[_d]; q = q[0] if isinstance(q, list) else q; q = q["path"] if isinstance(q, dict) else q; LAND[o["execution_id"]].append({"path": q, "sha256": o["sha256"]})
for r in map(json.loads, (SP / "Rev/rev_phase0_attempt_receipts.jsonl").read_text(encoding="utf-8").splitlines()):                                  # eleven whole-book landings name their files under outputs_sha256
    for q, h in (r.get("outputs_sha256") or {}).items() if r.get("record_kind") == "completion" else ():
        assert sha(SP / q) == h, q; LAND[r["amends_execution_id"]].append({"path": q, "sha256": h})
for o in next(v for k, v in M.items() if isinstance(v, list) and v and "reason" in v[0]): NOFILE[o["execution_id"]] += 1
for w in out:
    if w["run"].split("_")[2][:2] in ("pb", "wb") and w["phase"] == "preparation" and "review_" in w["run"]: w["phase"] = "review and close"          # these runs were written in the first receipt file
    if not isinstance(w["outputs"], list) or not w["outputs"]: w["outputs"] = LAND.get(w["run"], [])
    if NOFILE[w["run"]]: w["outputs_listed_without_a_saved_copy"] = NOFILE[w["run"]]
    w["completed"] = bool(w["outputs"]) or bool(NOFILE[w["run"]])
assert len({w["run"] for w in out}) == len(out), "two lines for one run"
Path(sys.argv[2]).write_text("".join(json.dumps(w, ensure_ascii=False) + "\n" for w in out), encoding="utf-8", newline="\n")
print(len(out), "runs", dict(collections.Counter(w["phase"] for w in out)), "| models", dict(collections.Counter(str(w["model_measured"]) for w in out)), "| no output on file", len([w for w in out if not w["completed"]]), "| gaps", len(gaps)); [print("  gap", g) for g in gaps[:12]]; print("  no output:", [w["run"] for w in out if not w["completed"]][:40])
