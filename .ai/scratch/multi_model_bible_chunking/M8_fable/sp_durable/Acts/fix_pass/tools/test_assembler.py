"""Self-test of Acts' record-check assembler on one trial packet: a clean synthetic answer must be WRITTEN; three planted faults must each be REFUSED.
usage (from SP): test_assembler.py ASSEMBLER.py PACKET_DIR WORK_DIR (WORK_DIR must not exist)"""
import json, re, subprocess, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); asm, pk, wk = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]); wk.mkdir(parents=False, exist_ok=False)
todo = sorted(pk.glob("todo_K*.json"))[-1]; T = json.loads(todo.read_text(encoding="utf-8")); M = "claude-sonnet-5-5"
def write(d, plant):
    d.mkdir()
    for p in T["parts"]:
        ft = (pk / p["files"][0]).read_text(encoding="utf-8"); g = []
        for k in p["ids"]:
            m = re.search(r"\*\*The reason\.\*\* (\S+ \S+ \S+)", ft[ft.index("## %s," % k):]); g.append({"decision_id": k, "grade": "real", "why": "The edge words named in the reason stand at the edge and the rival is named and answered.", "seam_words": [m.group(1)], "finding": None})
        recs = [{"decision_id": k, "entry": "true", "story": "true", "statements_checked": 3, "findings": [], "note": "looked up"} for k in p["ids"] if k not in p["no_entry"]]
        if plant == "thin_without_finding" and p is T["parts"][0]: g[0]["grade"] = "thin"
        if plant == "bad_seam" and p is T["parts"][0]: g[0]["seam_words"] = ["words that stand nowhere in the file at all"]
        if plant == "true_with_finding" and p is T["parts"][0] and recs:
            k = recs[0]["decision_id"]; e = {"id": T["reader"] + "-01", "decision_id": k, "where": "story", "kind": "missing", "text": "x", "record": "the record says so", "why": "the story leaves out the rival entirely here", "fixes": [{"old": "", "new": "add the rival"}]}
            (d / ("E%02d.json" % p["part"])).write_text(json.dumps({"part": p["part"], "reviewer_model": M, "records": recs, "findings": [e], "row_statements_false": [], "boundary_wrong": []}), encoding="utf-8")
        else: (d / ("E%02d.json" % p["part"])).write_text(json.dumps({"part": p["part"], "reviewer_model": M, "records": recs, "findings": [], "row_statements_false": [], "boundary_wrong": []}), encoding="utf-8")
        (d / ("G%02d.json" % p["part"])).write_text(json.dumps({"part": p["part"], "reviewer_model": M, "grades": g}), encoding="utf-8")
    if T["last_part"]: (d / "L.json").write_text(json.dumps({"reviewer_model": M, "words": [{"n": i, "verdict": "true", "why": "the row's words do not rest on it"} for i in range(1, T["words"] + 1)], "missing_from_list": []}), encoding="utf-8")
res = {}
for plant in ("clean", "thin_without_finding", "bad_seam", "true_with_finding"):
    d = wk / plant; write(d, plant); r = subprocess.run([sys.executable, "-B", asm, "--todo", str(todo), "--packet", str(pk), "--dir", str(d), "--attempt", "test#e1", "--out", str(d / "rc.json")], capture_output=True, text=True, encoding="utf-8")
    res[plant] = (r.returncode, (r.stdout.strip().split("\n") or [""])[0][:90])
ok = res["clean"][0] == 0 and all(res[p][0] == 1 for p in res if p != "clean")
print(json.dumps(res, ensure_ascii=False)); print("SELFTEST", "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
