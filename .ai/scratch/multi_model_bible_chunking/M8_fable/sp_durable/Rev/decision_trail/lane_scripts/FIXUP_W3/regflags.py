import json
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W3\work"
for fn in ("landed_suite.jsonl", "suite_copy.jsonl"):
    d = json.load(open(W + "\\" + fn + ".validator_report.json", encoding="utf-8"))["register"]
    print("==", fn, json.dumps(d["by_class"]))
    for f in d["flags"]:
        if any(c in json.dumps(f) for c in ("rule_verb", "cross_part", "schema_vocabulary", "staged_actor", "mark_as_agent", "author_wave")): print("  ", json.dumps(f, ensure_ascii=False)[:330])
