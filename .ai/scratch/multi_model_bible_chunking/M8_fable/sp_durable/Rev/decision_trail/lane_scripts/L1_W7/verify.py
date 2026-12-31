import json, hashlib, collections
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W7"
raw = open(OUT + r"\lens_L1_W7.json", "rb").read()
d = json.loads(raw.decode("utf-8"))
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in open(OUT + r"\work\W7_rows.jsonl", encoding="utf-8") if l.strip()}
problems = []
if b"\r" in raw: problems.append("CR byte")
need = ["attempt_id", "execution_id", "book", "lane", "part", "model_ordered", "rows_file", "rows_reviewed", "findings", "rows_checked",
        "target_answers", "tool_runs", "greek_collation", "summary", "unresolved_uncertainty", "e19_selfreport", "limit"]
problems += [f"missing {k}" for k in need if k not in d]
if d["rows_reviewed"] != sorted(rows): problems.append("rows_reviewed")
for f in d["findings"]:
    c = f["exact_correction"]; cur = rows[f["row_id"]][f["field"]]
    if ("no_correction_reason" in f) != (c is None): problems.append(f"{f['id']} reason/correction presence")
    if c:
        if c["field"] != f["field"]: problems.append(f"{f['id']} field")
        if isinstance(cur, str):
            if cur.count(c["old"]) != 1: problems.append(f"{f['id']} old count {cur.count(c['old'])}")
        elif c["old"] != cur: problems.append(f"{f['id']} old != whole value")
    if f["kind"] not in ("DEFECT", "CONCERN") or f["tier"] not in ("byte", "row", "tier", "wording") or not f["evidence"]:
        problems.append(f"{f['id']} enum/evidence")
# sequential application per row/field must still find each old once
by = collections.defaultdict(list)
for f in d["findings"]:
    if f["exact_correction"] and isinstance(rows[f["row_id"]][f["field"]], str): by[(f["row_id"], f["field"])].append(f)
for (rid, fld), fs in by.items():
    s = rows[rid][fld]
    for f in fs:
        if s.count(f["exact_correction"]["old"]) != 1: problems.append(f"{f['id']} not unique after sequential apply")
        s = s.replace(f["exact_correction"]["old"], f["exact_correction"]["new"])
rec = {"defects": sum(f["kind"] == "DEFECT" for f in d["findings"]), "concerns": sum(f["kind"] == "CONCERN" for f in d["findings"]),
       "by_tier": {k: sum(f["tier"] == k for f in d["findings"]) for k in ("byte", "row", "tier", "wording")}}
if rec != d["summary"]: problems.append("summary mismatch")
if len(d["rows_checked"]) != 15 or any(len(r["checks"]) != 7 for r in d["rows_checked"]): problems.append("rows_checked shape")
if any(len(c["result"]) < 40 for r in d["rows_checked"] for c in r["checks"]): problems.append("thin check")
if len(d["target_answers"]) != 3: problems.append("targets")
print("problems:", problems or "none")
print("summary:", d["summary"], "greek:", {k: d["greek_collation"][k] for k in ("strings_checked", "all_found")})
print("by row:", dict(collections.Counter(f["row_id"] for f in d["findings"])))
print("sha256:", hashlib.sha256(raw).hexdigest(), "bytes:", len(raw))
