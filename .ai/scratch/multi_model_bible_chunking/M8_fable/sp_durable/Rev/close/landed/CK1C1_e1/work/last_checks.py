import ast, importlib.util, json, os, re
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1C1"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
MSP = os.path.join(OUT, "mirror", "M8_fable", "sp_durable")
R = {}
spec = importlib.util.spec_from_file_location("bcl", os.path.join(MSP, "Rev", "review", "build_close_launch_rev.py"))
bcl = importlib.util.module_from_spec(spec); spec.loader.exec_module(bcl)
R["other_book"] = {b: bcl.other_book("The lane reads the rows as %s does, and reports.\n" % b) for b in
                   ("Mark", "Acts", "Job", "Ruth", "Romans", "Rom", "Daniel", "Luke", "Numbers", "Judges", "Kings", "Revelation")}
src = open(os.path.join(MSP, "Rev", "phase0_lanes", "build_launch.py"), encoding="utf-8").read()
tree = ast.parse(src)
for n in tree.body:
    if isinstance(n, ast.FunctionDef) and n.name in ("write_once", "sha"):
        R["build_launch." + n.name] = ast.get_source_segment(src, n)[:500]
    if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) in ("OTHER_BOOK", "OTHER_BOOK_ENGLISH", "SCR", "ARCHITECT_LINE", "FABLE_ARCHITECT_LINE"):
        R["build_launch." + n.targets[0].id] = ast.get_source_segment(src, n)[:300]
R["build_launch_names_with_LINE"] = sorted(getattr(n.targets[0], "id", "") for n in tree.body if isinstance(n, ast.Assign) and "LINE" in getattr(n.targets[0], "id", ""))
d = open(os.path.join(OUT, "work", "Rev__close__gen_support_sample_rev.py.diff"), encoding="utf-8").read().split("\n")
R["support_removed_sort_lines"] = [l[:220] for l in d if l.startswith("-") and ("sorted" in l or "[::5]" in l or "DEFECT" in l)]
d = open(os.path.join(OUT, "work", "Rev__close__gen_merged_params_rev.py.diff"), encoding="utf-8").read().split("\n")
R["merged_removed_key_lines"] = [l[:240] for l in d if l.startswith("-") and re.search(r"NQ-9|NQ-10|unit_regex|read_every_row\"|source_receipts_rel|NO_DUTY|extra_per_lane|budget", l)]
d = open(os.path.join(OUT, "work", "Rev__close__gen_close_evidence_rev.py.diff"), encoding="utf-8").read().split("\n")
R["evidence_removed"] = [l[:200] for l in d if l.startswith("-") and not l.startswith("---")][:30]
rows = [json.loads(x) for x in open(os.path.join(MSP, "Rev", "rows_v1_final.jsonl"), encoding="utf-8").read().split("\n") if x.strip()]
R["row_id_fields"] = {"decision_id_first3": [r["decision_id"] for r in rows[:3]], "writer_decision_id_first3": [r.get("writer_decision_id") for r in rows[:3]]}
json.dump(R, open(os.path.join(OUT, "work", "last_checks.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(R, ensure_ascii=False, indent=0)[:6000])
