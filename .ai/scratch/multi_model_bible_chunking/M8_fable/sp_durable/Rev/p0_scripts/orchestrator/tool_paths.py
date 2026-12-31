import json, re, sys
from pathlib import Path
# tool_paths.py TASKDIR AGENT: for each RUN tool named in a lane's commands, the path it was run from (no content printed)
p = next(Path(sys.argv[1]).rglob("agent-%s.jsonl" % sys.argv[2])); T = ["check_tiling.py", "citation_sweep.py", "check_marks.py", "_validate_writer_part_rev.py", "run_validator_suite.py", "sweep.py", "apply_part_ruling.py"]
seen = {}; tot = 0
for l in p.read_text(encoding="utf-8").splitlines():
    d = json.loads(l)
    if d.get("type") != "assistant": continue
    for c in d["message"].get("content", []):
        if c.get("type") != "tool_use": continue
        tot += 1; cmd = c["input"].get("command", "") if isinstance(c["input"], dict) else ""
        for t in T:
            for m in re.finditer(r"([^\s\"']*[\\/])?" + re.escape(t), cmd):
                pre = (m.group(1) or "").replace(chr(92), "/"); k = "SP" if "sp_durable/Rev/" in pre else ("OUT" if "rev_r/lane" in pre else (pre[-40:] or "bare"))
                seen.setdefault(t, {}).setdefault(k, 0); seen[t][k] += 1
print("tool calls", tot); [print(" ", t, v) for t, v in seen.items()]
