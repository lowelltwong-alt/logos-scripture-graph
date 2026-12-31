"""Prints the two rewritten rows and, for every other ordered row, the text around each changed place."""
import json
O = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W5"
rows = [json.loads(l) for l in open(O + r"\fixup_W5_rows.jsonl", encoding="utf-8")]
by = {r["span"]: r for r in rows}
for r in rows[:2]:
    for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        print("##", r["decision_id"], f, "\n" + r[f])
ch = json.load(open(O + r"\work\changes_partial.json", encoding="utf-8"))["changes"]
for c in ch:
    if c["order"] in ("FX-W5-01", "FX-W5-02"):
        continue
    v = by[c["span"]][c["field"]]
    v = " || ".join(v) if isinstance(v, list) else v
    a = c["after"]
    i = v.find(a) if a else -1
    print("##", c["order"], c["span"], c["field"], "\n   ..." + v[max(0, i - 130):i] + "[[" + a + "]]" + v[i + len(a):i + len(a) + 110] if a else "\n   deleted: " + c["before"])
