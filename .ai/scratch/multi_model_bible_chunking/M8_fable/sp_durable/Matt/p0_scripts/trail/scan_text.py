"""Run the lean viewer's text part for every decision of the plan; print each one that exits non-zero, with the last line of its error, and the lane it is in. usage (from SP): scan_text.py PLAN.json"""
import json, subprocess, sys
plan = json.load(open(sys.argv[1], encoding="utf-8")); bad = 0
for x in plan["shares"]:
    for d in x["decisions"]:
        r = subprocess.run([sys.executable, "-B", "Matt/p0_scripts/trail/rc_view.v3.py", "text", d[-3:]], capture_output=True, text=True, encoding="utf-8")
        if r.returncode: bad += 1; print(x["lane"], d, "exit", r.returncode, "|", (r.stderr.strip().splitlines() or [""])[-1][:120])
print("failing:", bad, "of", sum(len(x["decisions"]) for x in plan["shares"]))
