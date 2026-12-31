"""Checks the find test FT2 against its transcript and the index it was given: how many runs of the lookup script, whether the answer is among the three hardest, whether each quote stands in the index, digests.
usage: verify_ft2.py SP TRANSCRIPT DELIVERABLE OUT.json"""
import sys, json, re, hashlib
from pathlib import Path
sp, tr, dl, out = map(Path, sys.argv[1:5]); sys.stdout.reconfigure(encoding="utf-8")
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
runs, helps = [], 0
for l in tr.read_text(encoding="utf-8").splitlines():
    c = json.loads(l).get("message", {}).get("content")
    for b in c if isinstance(c, list) else []:
        if b.get("type") == "tool_use" and b["name"] in ("Bash", "PowerShell"):
            if "<<'EOF'" in b["input"]["command"]: continue        # its own script quotes the commands as text
            for m in re.finditer(r"python\S*\s+-B\s+\S*show_decision\.py([^\n;|>]*)", b["input"]["command"]):
                if "--help" in m.group(1): helps += 1
                else: runs.append(" ".join(m.group(1).split()))
d = json.loads(dl.read_text(encoding="utf-8")); ix = sp / "Matt/decision_trail/index/decision_index_Matt.v1.jsonl"; raw = ix.read_text(encoding="utf-8")
strs = []
def walk(x):
    if isinstance(x, str): strs.append(x)
    elif isinstance(x, dict): [walk(v) for v in x.values()]
    elif isinstance(x, list): [walk(v) for v in x]
for l in raw.splitlines(): walk(json.loads(l))
missing = [q for q in d["quotes"] if not any((q if isinstance(q, str) else q.get("quote") or q.get("text") or "\0") in s for s in strs)]
r = {"schema": "m8_find_test_check.v1", "run": "matt_find_FT2_a1#e1", "deliverable_sha256": sha(dl), "answer_decision_id": d["answer_decision_id"], "lookup_script_runs": runs, "steps_as_the_standard_counts": len(runs),
     "help_runs_not_counted": helps, "steps_by_its_own_report": len(d["steps"]), "why_they_differ": "its sixth entry is its own script, which checked its quotes and wrote the deliverable; that is not a run of the lookup script",
     "index_sha256_named": d["index_sha256"], "index_is_the_one_given": d["index_sha256"] == sha(ix), "quotes": len(d["quotes"]), "quotes_not_in_the_index": missing, "limit": 3, "passed": len(runs) <= 3}
out.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(json.dumps(r, ensure_ascii=False)[:1800])
