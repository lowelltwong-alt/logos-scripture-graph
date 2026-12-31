import json
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W6"
W = OUT + r"\work"
doc = json.load(open(OUT + r"\lens_L2O_W6.json", encoding="utf-8"))
rows = [json.loads(x) for x in open(W + r"\W6_rows.copy.jsonl", encoding="utf-8") if x.strip()]
by = {r["decision_id"]: r for r in rows}
n = 0
show = []
for f in doc["findings"]:
    c = f["exact_correction"]
    assert (c is None) == ("no_correction_reason" in f)
    if c is None: continue
    r = by[f["row_id"]]; v = r[c["field"]]
    if isinstance(v, str):
        assert v.count(c["old"]) == 1, f["id"]
        r[c["field"]] = v.replace(c["old"], c["new"]); show.append((f["id"], c["new"]))
    else:
        assert v == c["old"], f["id"]
        show.append((f["id"], " || ".join(b for a, b in zip(c["old"], c["new"]) if a != b)))
        r[c["field"]] = c["new"]
    n += 1
with open(W + r"\W6_rows.corrected_trial.jsonl", "w", encoding="utf-8", newline="\n") as h:
    for r in rows: h.write(json.dumps(r, ensure_ascii=False) + "\n")
print("applied", n)
for a, b in show: print(a, "=>", b)
keys = {"attempt_id","execution_id","book","lane","part","model_ordered","rows_file","rows_reviewed","findings","rows_checked","target_answers","tool_runs","greek_collation","end_review","summary","unresolved_uncertainty","e19_selfreport","limit"}
print("keys ok", set(doc) == keys, "rows_checked", len(doc["rows_checked"]), [len(x["checks"]) for x in doc["rows_checked"]])
ids = {f["id"] for f in doc["findings"]}
print("finding ids resolve", all(x["finding_id"] is None or x["finding_id"] in ids for r in doc["rows_checked"] for x in r["layer_recheck"]), "conflicts carry ids", all(x["finding_id"] for r in doc["rows_checked"] for x in r["layer_recheck"] if x["verdict"] == "CONFLICTS"))
print(json.dumps(doc["end_review"], ensure_ascii=False))
