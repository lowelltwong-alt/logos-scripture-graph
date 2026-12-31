# -*- coding: utf-8 -*-
"""Print the universals member of the corrected copy's suite report, and the register delta. Writes nothing."""
import json, os, collections
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W3\work"
a = json.load(open(os.path.join(WORK, "W3_rows.jsonl.validator_report.json"), encoding="utf-8"))
b = json.load(open(os.path.join(WORK, "W3_rows_corrected.jsonl.validator_report.json"), encoding="utf-8"))
print("universals before:", json.dumps(a["universals"], ensure_ascii=False)[:600])
print("universals after:", json.dumps(b["universals"], ensure_ascii=False)[:2500])
ka = collections.Counter((f["decision_id"], f["field"], f["class"], f["match"]) for f in a["register"]["flags"])
kb = collections.Counter((f["decision_id"], f["field"], f["class"], f["match"]) for f in b["register"]["flags"])
print("register delta:", [(k, kb[k] - ka[k]) for k in set(ka) | set(kb) if kb[k] != ka[k]])
