"""finalize.py: writes fixup_W5_changes.json from the build's change list and the tools' saved outputs."""
import collections, hashlib, json, re
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_FIXUP_W5"
W = OUT + "\\work\\"
def j(p):
    t = open(W + p, encoding="utf-8").read()
    return json.loads(t[t.index("{"):t.rindex("}") + 1])
def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()
P = j("changes_partial.json")
C = j("check.out.json")
T, V, S = j("t_tiling.txt"), j("t_part.txt"), j("t_suite.txt")
N, Lr = j("copy_W5_rows.jsonl.validator_report.json"), j("landed_W5_rows.jsonl.validator_report.json")
rows = sha(OUT + r"\fixup_W5_rows.jsonl")
assert rows == sha(W + "copy_W5_rows.jsonl") == C["rows_sha256"] and C["errors"] == []
assert T["status"] == "GREEN" and V["verdict"] == "GREEN" and S["hard_status"] == "GREEN"
cs = open(W + "t_citation.txt", encoding="utf-8").read()
cm = open(W + "t_marks.txt", encoding="utf-8").read()
st = [re.findall(r'"status": "(\w+)"', x)[-1] for x in (cs, cm)]
reg = lambda r: r["register"]["by_class"]
out = {
    "attempt_id": "rev_review_fixup_w5_a1", "execution_id": "rev_review_fixup_w5_a1#e1", "book": "Rev", "part": "W5",
    "rows_file_sha256": "f560e0294099c67ca861ccc10261d06b06870ee8fd87fba24cb07a005d73e115",
    "ruling_sha256": P["ruling_sha256"],
    "fixup_rows_sha256": rows,
    "id_map": P["id_map"],
    "changes": P["changes"],
    "blocked": [],
    "checks": {
        "tiling": f"check_tiling.py <copy> --range Rev.8.6-Rev.11.14: {T['status']}, {T['verses_covered']}/{T['verses_expected']} verses, {T['decisions']} rows, problems {len(T['problems'])}",
        "part_validator": f"_validate_writer_part_rev.py <copy> --part W5: {V['verdict']}, problems {len(V['problems'])}, warnings {len(V['warnings'])}: " + " | ".join(V["warnings"])
            + ". Answered: 8:6 states a warrant for each face in boundary_rationale and says it stands outside the listed candidates; 8:13 and 9:1-9:12 are the landed rows' own warnings, answered in those rows; orders 03 to 08 edit their prose and no order moves their spans",
        "suite": f"run_validator_suite.py <copy>: hard_status {S['hard_status']}, dead members {len(S['dead_members'])}; per check {json.dumps(S['per_check'])}. Flags left: universals {N['universals']['flag_count']} (landed {Lr['universals']['flag_count']}), register {reg(N)} (landed {reg(Lr)}); lexical triage, not HARD: they are file names that section 8 rule 3 asks for beside EXTRACTED and MEASURED, and ordinary words (each, strongest, continuous)",
        "citation_sweep_direct": f"citation_sweep.py <copy>: status {st[0]}", "check_marks_direct": f"check_marks.py <copy>: status {st[1]}",
        "greek": "work/check.py: " + C["greek"] + "; every run is a byte substring of its verse in Rev_rp.txt or Rev_sbl.txt",
        "diff": "work/check.py, rows matched by span: " + C["diff"] + ". " + C["spans"],
        "unordered_fields_equal": True,
    },
    "notes": [
        "row_id in every change is the LANDED id; span names the new row; id_map gives the new ids. The order FX-W5-01 sentence 'row ids and chunk_index_in_book follow the writer brief's schema' and the orchestrator's clarification move decision_id, writer_decision_id and chunk_index_in_book by one from 8:8 on; nothing else of an unordered row changes.",
        "No prose field of any row names a W5 row by id (work/look.py on the landed rows, work/check.py on the new rows: 0 hits), so nothing is listed for the boss under that head.",
        "FX-W5-02's change is inside the 8:7 row's device_notes, which FX-W5-01 also rewrites; it is listed under both orders.",
        "The MEASURED claims of the 8:6 and 8:7 rows name fixup_w5_measure.py; the script and its output are work/fixup_w5_measure.py and work/fixup_w5_measure.out.json (script sha256 " + sha(W + "fixup_w5_measure.py") + ").",
        "confidence is not a field the order names: both new rows keep the landed medium_low.",
        "The ruling counts verse words from 0 (its words 12-13 of Rev.9.20 are words 13-14 counted from 1); its Greek strings are all exact slices.",
        "This lane's brief says strategy sections 8, 10 and 11 are 'copied below' and copies section 8 only; sections 10 and 11 were read in book_strategy_Rev.md.",
        "items.jsonl and cursor.json were written order by order inside the build script's run, and the build was run again after corrections; they were not written as separate sittings.",
    ],
}
open(OUT + r"\fixup_W5_changes.json", "wb").write((json.dumps(out, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print("rows", rows)
print("changes", sha(OUT + r"\fixup_W5_changes.json"), len(out["changes"]), "changes")
print("measure mentions", [(json.loads(l)["decision_id"], l.count("fixup_w5_measure.py")) for l in open(OUT + r"\fixup_W5_rows.jsonl", encoding="utf-8")][:3])
for k, v in out["checks"].items():
    print("-", k, ":", v)
print("schema_vocabulary", [(x["decision_id"], x["field"], x["match"]) for x in N["register"]["flags"] if x["class"] == "schema_vocabulary"], "landed", [(x["decision_id"], x["field"], x["match"]) for x in Lr["register"]["flags"] if x["class"] == "schema_vocabulary"])
print("universals new rows 0,1:", [x["claim"] for x in N["universals"]["flags"] if x["path"].startswith(("[0]", "[1]"))])
for l in open(OUT + r"\fixup_W5_rows.jsonl", encoding="utf-8").read().split("\n")[:2]:
    r = json.loads(l)
    print(r["decision_id"], r["span"], r["unit_type"], r["confidence"], r["observed_substrate_signals"])
    print("\n".join("   " + x for x in r["boundary_evidence_refs"]))
