"""Matthew: which run transcripts exist on this computer (ruling R248, R249: a measured list, made by a script).
For each run of decision_trail/worker_runs.v*.jsonl (the newest): the transcript's place below the project's own folder, size, lines, sha256, whether the last line is whole, and whether the run id and the brief's name stand inside it.
A transcript is never committed: this list holds places, counts and digests only. The projects folder is an argument; neither it nor the project's folder name, which holds a user name, is written down.
usage: list_transcripts_matt.py PROJECTS_DIR OUT.json   (run from SP; OUT is create-only)"""
import datetime, hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
PROJ, OUT = Path(sys.argv[1]), Path(sys.argv[2]); B = Path("Matt")
W = max(B.glob("decision_trail/worker_runs.v*.jsonl"), key=lambda p: int(p.name.split(".v")[1].split(".")[0])); wb = W.read_bytes()
runs = [json.loads(x) for x in wb.decode("utf-8").splitlines()]
have = {}
for p in PROJ.glob("*/*/subagents/**/agent-*.jsonl"): have.setdefault(p.stem.removeprefix("agent-"), []).append(p)
rows = []
for r in runs:
    a = r["agent_id"]; ps = have.get(a, []); e = {"run": r["run"], "found": len(ps)}
    brief = Path(r["instructions"]["path"]).name if isinstance(r["instructions"], dict) and r["instructions"].get("path") else None
    for p in ps[:1]:
        d = p.read_bytes(); t = d.decode("utf-8", "replace"); lines = t.splitlines()
        try: json.loads(lines[-1]); whole = True
        except Exception: whole = False
        ids = {json.loads(x).get("agentId") for x in lines[:1]}
        e |= {"path": "/".join(p.relative_to(PROJ).parts[1:]), "bytes": len(d), "lines": len(lines), "sha256": hashlib.sha256(d).hexdigest(), "last_line_is_whole": whole,
              "own_id_inside_matches": ids == {a}, "run_id_inside": r["run"] in t or r["run"].split("#")[0] in t, "brief_named_inside": bool(brief) and brief in t}
    rows.append(e)
f = [e for e in rows if e["found"]]
IDS = {r["agent_id"] for r in runs}; own = sorted(p.as_posix() for p in Path("..").rglob("*") if any(i in p.name for i in IDS))
o = {"schema": "m8_transcripts_on_disk.v1", "book": "Matt", "measured_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "written_by": Path(sys.argv[0]).name,
     "tier": {"MEASURED": "that these files exist on this computer at measured_at, with these sizes, line counts and digests", "NOT MEASURED": "whether each transcript is complete"},
     "paths_are_below": "this project's folder in Claude Code's projects folder, on the computer that ran the work", "worker_list": {"path": "sp_durable/" + W.as_posix(), "sha256": hashlib.sha256(wb).hexdigest()},
     "runs": len(rows), "transcripts_found": len(f), "found_more_than_once": [e["run"] for e in rows if e["found"] > 1], "not_found": [e["run"] for e in rows if not e["found"]],
     "distinct_digests": len({e["sha256"] for e in f}), "bytes_total": sum(e["bytes"] for e in f), "lines_total": sum(e["lines"] for e in f),
     "own_id_inside_matches": sum(e["own_id_inside_matches"] for e in f), "run_id_not_inside": [e["run"] for e in f if not e["run_id_inside"]], "brief_not_named_inside": [e["run"] for e in f if not e["brief_named_inside"]],
     "last_line_is_whole": sum(e["last_line_is_whole"] for e in f), "files_in_the_campaign_folder_named_after_a_run": own, "transcripts": rows}
with OUT.open("x", encoding="utf-8", newline="\n") as h: h.write(json.dumps(o, ensure_ascii=False, indent=1) + "\n")
print({k: (v if not isinstance(v, list) else (len(v), v[:6])) for k, v in o.items() if k not in ("transcripts", "tier")})
