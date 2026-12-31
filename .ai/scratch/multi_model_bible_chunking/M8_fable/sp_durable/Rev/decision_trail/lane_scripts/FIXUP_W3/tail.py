import json
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W3\work"
r = [json.loads(l) for l in open(W + r"\new_rows.jsonl", encoding="utf-8")]
d = r[0]["device_notes"]; print(d[d.index("An edition's punct"):]); print()
for c in json.load(open(W + r"\part_changes.json", encoding="utf-8"))["changes"]:
    print("*", c["order"], c["row_id"], c["field"], c.get("entry", ""), "\n  ->", c["after"])
rep = json.load(open(W + r"\suite_copy.jsonl.validator_report.json", encoding="utf-8"))
print("register by_class", json.dumps(rep["register"]["by_class"])[:500])
print("universals", [(f["path"], f["claim"]) for f in rep["universals"]["flags"]])
