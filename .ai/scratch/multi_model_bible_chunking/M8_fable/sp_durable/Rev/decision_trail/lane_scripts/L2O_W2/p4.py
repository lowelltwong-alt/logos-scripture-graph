import json
q = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2\work\tool_runs.json"
t = json.load(open(q, encoding="utf-8"))
assert t[-1]["result"] == "PENDING"
t[-1]["result"] = "suite hard_status GREEN, 272 triage flags, all from register; greek_normalize_dryrun ok 157, defects 0; citation_sweep GREEN; check_marks GREEN, 0 flags; part validator GREEN, 0 problems, 13 warnings as before"
json.dump(t, open(q, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
