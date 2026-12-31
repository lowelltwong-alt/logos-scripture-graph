import json
WK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W1\work"
rep = json.load(open(WK + r"\W1_rows.jsonl.validator_report.json", encoding="utf-8"))
for e in rep["universals"]["flags"]:
    print("U", e["path"], "|", e["claim"], "|", e["context"][:150])
for e in rep["register"]["flags"]:
    if e["class"] not in ("governance_tooling", "staged_file_stem", "strategy_citation"):
        print("R", e["decision_id"], e["field"], e["class"], "|", e["match"], "|", e["context"][:140])
