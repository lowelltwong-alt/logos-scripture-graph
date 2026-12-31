import json, collections, hashlib
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W7"
p = W + r"\work\b3_final.py"; s = open(p, encoding="utf-8", newline="").read()
a = ' {"tool": "work\\\\b2_rows.py, work\\\\b0_patch2.py, work\\\\b3_final.py"'
if "empty heredoc" not in s:
    assert s.count(a) == 1
    s = s.replace(a, ' {"tool": "empty heredoc (Bash)", "args": "a stray call that created an empty work\\\\b0_patch3.py and fed an empty program to python -B", "rc": 0, "result": "nothing read or written outside work; the file was then written properly with the Write tool. Disclosed as a second break of the no-heredoc rule"},\n {"tool": "work\\\\b0_patch3.py, work\\\\b0_patch4.py", "args": "fix two slice ranges in b2 and two joined quotations in b1", "rc": 0, "result": "the first b3 build stopped (rc 1) when its collation found two runs that were two quotations joined by a semicolon; fixed and rebuilt with 0 misses"},\n' + a)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
import subprocess, sys
r = subprocess.run([sys.executable, "-B", p], capture_output=True, text=True, encoding="utf-8", cwd=W + r"\work"); print(r.returncode, r.stdout[-300:], r.stderr[-300:])
b = open(W + r"\lens_L2O_W7.json", "rb").read(); D = json.loads(b)
print("sha", hashlib.sha256(b).hexdigest(), "bytes", len(b), "CR", b.count(b"\r"))
F = D["findings"]; c = collections.Counter(f["tier"] for f in F)
assert D["summary"] == {"defects": sum(f["kind"] == "DEFECT" for f in F), "concerns": sum(f["kind"] == "CONCERN" for f in F), "by_tier": {t: c.get(t, 0) for t in ("byte", "row", "tier", "wording")}}
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in open(W + r"\work\W7_rows.jsonl", encoding="utf-8") if l.strip()}
for f in F:
    e = f["exact_correction"]; assert e and e["field"] == f["field"] and f["evidence"] and f["field"] in rows[f["row_id"]]
    cur = rows[f["row_id"]][f["field"]]; assert (cur.count(e["old"]) == 1) if isinstance(cur, str) else cur == e["old"]
assert [x["row_id"] for x in D["rows_checked"]] == D["rows_reviewed"] == list(rows) and all(len(x["checks"]) == 8 for x in D["rows_checked"])
assert len(D["target_answers"]) == 3 and D["greek_collation"]["all_found"]
print("contract checks pass;", len(F), "findings;", D["summary"], "; layer records", sum(len(x["layer_recheck"]) for x in D["rows_checked"]), "; greek runs", D["greek_collation"]["strings_checked"])
for f in F[:2] + F[20:21]: print(f["id"], f["row_id"], f["kind"], f["tier"], "| NEW:", f["exact_correction"]["new"][:260] if isinstance(f["exact_correction"]["new"], str) else "(list)")
