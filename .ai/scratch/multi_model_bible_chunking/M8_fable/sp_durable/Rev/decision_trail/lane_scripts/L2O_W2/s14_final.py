import json, hashlib, sys
O = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W2"
b = open(O + r"\lens_L2O_W2.json", "rb").read()
D = json.loads(b.decode("utf-8")); bad = []
if b"\r" in b: bad.append("CR")
rows = {}
for l in open(O + r"\work\W2_rows.jsonl", encoding="utf-8"):
    if l.strip(): d = json.loads(l); rows[d["decision_id"]] = d
keys = ["attempt_id","execution_id","book","lane","part","model_ordered","rows_file","rows_reviewed","findings","rows_checked","target_answers","tool_runs","greek_collation","end_review","summary","unresolved_uncertainty","e19_selfreport","limit"]
if list(D) != keys: bad.append(("keys", list(D)))
for f in D["findings"]:
    ec = f["exact_correction"]; cur = rows[f["row_id"]][f["field"]]
    if ec is None:
        if "no_correction_reason" not in f: bad.append(f["id"])
    else:
        if "no_correction_reason" in f or ec["field"] != f["field"]: bad.append(f["id"])
        ok = cur.count(ec["old"]) == 1 if isinstance(cur, str) else cur == ec["old"]
        if not ok or ec["new"] == ec["old"]: bad.append(f["id"])
    if not f["evidence"] or f["kind"] not in ("DEFECT","CONCERN") or f["tier"] not in ("byte","row","tier","wording"): bad.append(f["id"])
fid = {f["id"] for f in D["findings"]}
if [r["row_id"] for r in D["rows_checked"]] != list(rows) or D["rows_reviewed"] != list(rows): bad.append("rows")
for r in D["rows_checked"]:
    if len(r["checks"]) != 8: bad.append(r["row_id"])
    for x in r["layer_recheck"]:
        v = rows[r["row_id"]][x["claim"]["field"]]; v = v if isinstance(v, str) else "\n".join(v)
        if x["claim"]["text"] not in v or x["verdict"] not in ("HOLDS","CONFLICTS","UNAVAILABLE") or (x["finding_id"] and x["finding_id"] not in fid): bad.append(x)
s = D["summary"]
if s["defects"] + s["concerns"] != len(D["findings"]) or sum(s["by_tier"].values()) != len(D["findings"]): bad.append("summary")
items = [json.loads(l) for l in open(O + r"\work\items.jsonl", encoding="utf-8")]
print("bad", bad, "| findings", len(D["findings"]), s, "| items", len(items), open(O + r"\work\cursor.json").read().strip())
print("collation", D["greek_collation"]["strings_checked"], D["greek_collation"]["all_found"])
h = "L2O-W2-001"; print([c["result"][:130] for c in D["rows_checked"][0]["checks"] if c["step"].startswith("4")])
print([e for e in D["findings"][1]["evidence"]][0][:330])
print("tool_runs last", D["tool_runs"][-1]["result"][:200])
print("sha256", hashlib.sha256(b).hexdigest(), len(b))
