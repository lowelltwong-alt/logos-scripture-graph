import json, hashlib, os
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W5"
p = os.path.join(OUT, "lens_L1_W5.json")
d = json.load(open(p, encoding="utf-8"))
d["tool_runs"].append({"tool": "s07_build.py (own)", "args": "work/W5_rows.jsonl; witnesses via rev_lib; writes lens_L1_W5.json, work/items.jsonl, work/cursor.json, work/W5_rows_corrected.jsonl", "rc": 0,
    "result": "12 findings (3 DEFECT, 9 CONCERN); every exact_correction old occurs once in its field and was applied to a private copy; 34 Greek runs in this deliverable re-sliced from the witnesses and byte-found; 13 units saved, cursor DONE"})
d["tool_runs"].append({"tool": "run_validator_suite.py", "args": "work/W5_rows_corrected.jsonl (the rows with all 12 corrections applied)", "rc": 0,
    "result": "hard_status GREEN; dead_members none; citation_sweep, web_quotes, refs_mirror, mark_symmetry, ngram7, cap_sweep, role_tokens, placeholders GREEN; normalizer ok=229 fixed=0 defects=0"})
need = ["attempt_id", "execution_id", "book", "lane", "part", "model_ordered", "rows_file", "rows_reviewed", "findings", "rows_checked", "target_answers", "tool_runs", "greek_collation", "summary", "unresolved_uncertainty", "e19_selfreport", "limit"]
assert list(d.keys()) == need, list(d.keys())
assert len(d["rows_reviewed"]) == 13 and len(d["rows_checked"]) == 13 and all(len(r["checks"]) == 7 for r in d["rows_checked"])
by = {"byte": 0, "row": 0, "tier": 0, "wording": 0}
for f in d["findings"]:
    by[f["tier"]] += 1
    assert (f["exact_correction"] is None) == ("no_correction_reason" in f)
assert d["summary"] == {"defects": 3, "concerns": 9, "by_tier": by}
s = json.dumps(d, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in s
open(p, "w", encoding="utf-8", newline="\n").write(s)
print(d["rows_checked"][0]["checks"][1]["result"][:160])
print(d["rows_checked"][5]["checks"][3]["result"][:200])
print("sha256", hashlib.sha256(open(p, "rb").read()).hexdigest(), "bytes", os.path.getsize(p))
