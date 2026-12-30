"""Orchestrator edit 1 after the fix pass: W8-001 (11:1-11) frontier_flag_considered true -> false. usage: orch_edit_1.py FIX_OUT OUT"""
import json, sys
I, O = sys.argv[1:3]; t = open(I + "/rows_fixed.jsonl", encoding="utf-8").read().split("\n"); a, b = '"frontier_flag_considered": true', '"frontier_flag_considered": false'
k = [i for i, l in enumerate(t) if l and json.loads(l)["decision_id"] == "W8-001"]; assert len(k) == 1 and t[k[0]].count(a) == 1; t[k[0]] = t[k[0]].replace(a, b)
open(O + "/rows_fixed.jsonl", "w", encoding="utf-8", newline="\n").write("\n".join(t))
L = json.load(open(I + "/FIX_LOG.json", encoding="utf-8")); it = [x for x in L["items"] if x["n"] == 1]; assert len(it) == 1 and it[0]["status"] == "done"; f = it[0]["rows"]["W8-001"]; assert "frontier_flag_considered" not in f; f.append("frontier_flag_considered")
it[0]["note"] = (it[0].get("note") or "").rstrip() + " Orchestrator edit 1, after the pass: the flag for the end review is set to false, because the ruled row holds no open question."
json.dump(L, open(O + "/FIX_LOG.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(it[0])
