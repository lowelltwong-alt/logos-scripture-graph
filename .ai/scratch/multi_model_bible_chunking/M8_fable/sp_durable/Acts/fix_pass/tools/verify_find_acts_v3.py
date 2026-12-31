"""Checks a find test against its own transcript and the index it was given. Written before the launch, so the way of counting is fixed beforehand.
A step is one run of the lookup script (the standard's definition); --help is not counted. Every run counts, however python is called and however many stand in one command.
What a count from the text of a command can't settle (a loop, xargs, a script of its own that calls the lookup script) is listed under `to_judge`, and the test isn't called passed while that list is not empty.
Also listed there: any other opening of the index by a tool (its own quote check is allowed by the brief, so that is for a person to read), --full, and an opening of a project file that isn't among the inputs.
Version 2: version 1 counted a whole command saved in a variable (S="python ... show_decision.py --unit X"; $S --open; $S --trail) as one run, whatever number of times it was started. Run FT1 of Acts did that. Now each start counts and the saving does not; a shell function round the script, and a count that differs from the finder's own, are listed under `to_judge`.
Version 3: version 2 took $SP for the variable $S when both were set, and so counted the lines S="$SP/...show_decision.py" and I="$SP/..." of run FT2 as two more runs (6 where 4 were run). A variable's name is now matched whole.
usage (from sp_durable): verify_find_acts_v2.py TRANSCRIPT DELIVERABLE BRIEF OUT.json RUN (create-only)"""
import hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
tr, dl, br, out, run = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]), sys.argv[5]
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
sys.path.insert(0, str(Path("campaign/decision_index").resolve()))
import gen_decision_index as G  # noqa: E402
IX, ROWS = Path("Acts/decision_trail/index/decision_index_Acts.v1.jsonl"), Path("Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl")
ALLOWED = ("show_decision.py", "decision_index_acts.v1.jsonl", "glossary.v1.md", "reviewer_continuation_contract.v1.md", "brief_find_")
steps, helps, judge, calls, models = [], 0, [], 0, {}
HERE = re.compile(r"<<-?\s*['\"]?(\w+)['\"]?[^\n]*\n.*?\n\s*\1\s*(?:\n|$)", re.S)
for l in tr.read_text(encoding="utf-8").splitlines():
    m = json.loads(l).get("message") or {}
    if m.get("model"): models[m["model"]] = models.get(m["model"], 0) + 1
    for b in m.get("content") if isinstance(m.get("content"), list) else []:
        if b.get("type") != "tool_use": continue
        calls += 1; i = b.get("input") or {}; whole = json.dumps(i, ensure_ascii=False)
        if b["name"] in ("Bash", "PowerShell"):
            c = i.get("command", ""); body = HERE.sub("\n", c)
            if body != c and "show_decision.py" in c and re.search(r"subprocess|os\.system|show_decision\.py['\"]?\s*,", c): judge.append({"why": "a script of its own names the lookup script", "command": c[:600]})
            saved = []
            var = dict(re.findall(r"(?m)(?:^|[;&]\s*|\s)(\w+)=([\"']?[^\s;&]*show_decision\.py[\"']?)", body))
            for w in re.finditer(r"""(?:^|[;&\n]|\s)(\w+)=(["'])((?:(?!\2)[^\n])*show_decision\.py(?:(?!\2)[^\n])*)\2""", body):
                name, tail = w.group(1), w.group(3).split("show_decision.py", 1)[1]
                if name in var: continue
                body = body.replace(w.group(0), " ", 1)
                uses = [tail + " " + x.group(1) for x in re.finditer(r"\$\{?%s(?!\w)\}?[\"']?((?:[^\n;|>&])*)" % name, body)]
                saved += uses
            if re.search(r"\w+\s*\(\)\s*\{[^}]*show_decision|\balias\b[^\n]*show_decision|\beval\b", body): judge.append({"why": "a function, an alias or eval round the lookup script", "command": c[:600]})
            runs = saved + [x.group(1) for x in re.finditer(r"show_decision\.py[\"']?((?:[^\n;|>&\\]|\\.|\\\n)*)", body)]
            runs = [r for r in runs if not (r.strip() == "" and re.search(r"sha256|Get-FileHash|=[\"']?\S*show_decision\.py", body, re.I))]
            for v in var: runs += [x.group(1) for x in re.finditer(r"\$\{?%s(?!\w)\}?[\"']?((?:[^\n;|>&])*)" % v, body)]
            hashed = bool(re.search(r"sha256sum|Get-FileHash|hashlib|certutil", body, re.I))
            for r in runs:
                a = " ".join(r.split())
                if re.search(r"(^|\s)(--help|-h)(\s|$)", a): helps += 1
                elif hashed and not a.lstrip().startswith("--"): continue
                else: steps.append(a)
            if runs and re.search(r"\b(for|foreach|while|xargs|ForEach-Object)\b", body) and not hashed: judge.append({"why": "a loop round the lookup script", "command": c[:600]})
            if "--full" in body: judge.append({"why": "--full", "command": c[:600]})
            if re.search(r"decision_index_Acts", c) and not runs: judge.append({"why": "the index was opened without the lookup script (its own quote check is allowed)", "command": c[:600]})
            if re.search(r"(^|[;&|]\s*)(ls|find|dir|tree|Get-ChildItem|gci|rg|git)\b", body): judge.append({"why": "a listing, a search or git", "command": c[:600]})
        elif b["name"] in ("Glob", "Grep", "LS"): judge.append({"why": "a listing or a search", "command": b["name"] + " " + whole[:500]})
        elif b["name"] in ("Read", "Write", "Edit"):
            p = i.get("file_path", "").replace("\\", "/").lower()
            if "show_decision" in whole and b["name"] != "Read" and re.search(r"subprocess|os\.system", whole): judge.append({"why": "a script of its own names the lookup script", "command": p})
            if "/m8_fable/" in p and not any(a in p for a in ALLOWED): judge.append({"why": "a project file that is not an input", "command": p})
            if p.endswith("decision_index_acts.v1.jsonl") or p.endswith("show_decision.py"): judge.append({"why": "opened as text", "command": p})
_own = json.loads(dl.read_text(encoding="utf-8")).get("steps")
if (len(_own) if isinstance(_own, list) else _own) != len(steps): judge.append({"why": "the finder's own number of steps differs from the count here", "command": f"own {len(_own) if isinstance(_own, list) else _own}, counted {len(steps)}"})
d = json.loads(dl.read_text(encoding="utf-8")); raw = IX.read_text(encoding="utf-8"); strs = []
def walk(x):  # noqa: E302
    if isinstance(x, str): strs.append(x)
    elif isinstance(x, dict): [walk(v) for v in x.values()]
    elif isinstance(x, list): [walk(v) for v in x]
for l in raw.splitlines(): walk(json.loads(l))
q = [x if isinstance(x, str) else x.get("quote") or x.get("text") or "\0" for x in d["quotes"]]
miss = [x for x in q if not any(x in s for s in strs)]
rows = [json.loads(l) for l in raw.splitlines() if l.strip()]
top = [r["decision_id"] for r in sorted(rows, key=G.hardest_first)[:3]]
fits = {"three_steps_or_fewer": len(steps) <= 3, "one_of_the_three_hardest": d["answer_decision_id"] in top, "gives_a_reason": isinstance(d.get("answer"), str) and len(d["answer"].split()) >= 20,
        "index_is_the_one_given": d["index_sha256"] == sha(IX) and sha(IX) in br.read_text(encoding="utf-8"), "rows_named_right": d["rows_sha256"] == sha(ROWS), "record_named_right": d["disputes_sha256"] == sha("Acts/disputes.json"), "every_quote_in_the_index": bool(q) and not miss}
r = {"schema": "m8_find_test_check.v1", "run": run, "deliverable_sha256": sha(dl), "answer_decision_id": d["answer_decision_id"], "three_hardest": top, "lookup_script_runs": steps, "steps_as_the_standard_counts": len(steps),
     "help_runs_not_counted": helps, "steps_by_its_own_report": len(d["steps"]), "index_sha256_named": d["index_sha256"], "quotes": len(q), "quotes_not_in_the_index": miss, "limit": 3, "tool_calls": calls, "models": models,
     "fits": fits, "to_judge": judge, "passed": all(fits.values()) and not judge, "passed_if_the_listed_calls_are_allowed": all(fits.values())}
with open(out, "xb") as f: f.write((json.dumps(r, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({k: v for k, v in r.items() if k not in ("to_judge",)}, ensure_ascii=False)[:2500]); print("to_judge", len(judge)); [print("-", j["why"], "|", j["command"][:300].replace("\n", " / ")) for j in judge]
