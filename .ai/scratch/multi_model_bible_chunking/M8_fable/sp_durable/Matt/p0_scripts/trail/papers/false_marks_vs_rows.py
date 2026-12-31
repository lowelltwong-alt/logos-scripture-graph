"""Compare every statement a reader of the record called false with the text of the rows in force (asked for by the coordinating session, R272 point 5).
Two sources, so that neither can hide a mark from the other: the findings of the reader test that are called false, and every mark 'false' in the readers' own report files
(the five earlier readers K1-K5 included, whose findings stand on an older copy of the record and are not in the reader test), with every line of their lists row_statements_false whatever kind it names.
For each: the runs of five words of the quotation that stand in any text of any row, with the row, the field and the share. A shared run is a place to read, not yet a fault.
Run from sp_durable: false_marks_vs_rows.py READER_TEST.json ROWS.jsonl OUT.json (OUT must not exist)"""
import collections, glob, json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
T, R, OUT = sys.argv[1:4]
if os.path.exists(OUT): sys.exit("STOPPED: %s exists" % OUT)
J = lambda p: json.load(open(p, encoding="utf-8"))
words = lambda s: re.findall(r"\w+", s.lower()); n8 = lambda s: " ".join(words(s))
runs = lambda s: {" ".join(w[i:i + 5]) for w in [words(s)] for i in range(len(w) - 4)}
def leaves(v, p=""):
    if isinstance(v, str): yield p, v
    elif isinstance(v, dict):
        for k, w in v.items(): yield from leaves(w, p + "/" + str(k))
    elif isinstance(v, list):
        for i, w in enumerate(v): yield from leaves(w, "%s/%d" % (p, i))
def marks(v, p, did):
    if isinstance(v, dict):
        did = v.get("decision_id") or did
        if v.get("kind") == "false" or v.get("verdict") == "false" or "/row_statements_false/" in p + "/": yield p, did, v
        for k, w in v.items(): yield from marks(w, p + "/" + k, did)
    elif isinstance(v, list):
        for i, w in enumerate(v): yield from marks(w, "%s/%d" % (p, i), did)
rows = [json.loads(x) for x in open(R, encoding="utf-8") if x.strip()]
ROW = [(r["decision_id"], p[1:], runs(t), n8(t)) for r in rows for p, t in leaves(r)]
A = [{"source": "the reader test", "id": f["id"], "reader": f["reader"], "decision": f.get("decision_ids"), "where": f.get("where"), "quoted": f["text"], "why": f.get("why"), "how_answered": f.get("how")} for f in J(T)["findings"] if f["kind"] == "false"]
files = [f.replace("\\", "/") for f in sorted(glob.glob("Matt/decision_trail/readers/K*/record_check_K*.json") + glob.glob("Matt/decision_trail/readers/FC/s*/fc_verdicts*.json")) if ".pre_" not in f]
B = [{"source": f, "id": p, "reader": f.split("/")[-2] if "/FC/" not in f else "FC " + f.split("/")[-2], "decision": did, "where": re.sub(r"/\d+", "", p)[1:], "quoted": v.get("text") or v.get("words") or v.get("word") or "", "why": v.get("why"), "how_answered": None} for f in files for p, did, v in marks(J(f), "", None)]
def hits(q):
    a, n = runs(q), n8(q); out = []
    for d, p, b, t in ROW:
        s = a & b
        if s or (len(words(q)) > 2 and n in t): out.append({"decision_id": d, "field": p, "share_of_the_quotation": round(len(s) / len(a), 3) if a else 1.0, "whole": bool(n) and n in t})
    return sorted(out, key=lambda h: -h["share_of_the_quotation"])[:6]
have = {n8(a["quoted"])[:120] for a in A}
for x in A + B: x["in_rows"] = hits(x["quoted"])
for x in B: x["also_in_the_reader_test"] = n8(x["quoted"])[:120] in have
res = {"schema": "m8_false_marks_vs_rows.v1", "book": "Matt", "made_by": "Matt/p0_scripts/trail/false_marks_vs_rows.py", "reader_test": T, "rows": R, "report_files": len(files), "rows_compared": len(rows), "row_texts_compared": len(ROW),
 "counts": {"false_in_the_reader_test": len(A), "false_marks_in_the_reports": len(B), "of_them_not_worded_so_in_the_reader_test": sum(not x["also_in_the_reader_test"] for x in B), "no_quotation": sum(not x["quoted"] for x in A + B), "whole_quotation_still_in_a_row": sum(any(h["whole"] for h in x["in_rows"]) for x in A + B)}, "marks": A + B}
open(OUT, "w", encoding="utf-8", newline="\n").write(json.dumps(res, ensure_ascii=False, indent=1) + "\n")
print(json.dumps(res["counts"])); print(collections.Counter(x["where"] for x in B)); print("files", len(files), "row texts", len(ROW))
for x in A + B:
    if any(h["whole"] or h["share_of_the_quotation"] >= .5 for h in x["in_rows"]): print(x["reader"][:26], str(x["id"])[:40], str(x["decision"])[-6:], [(h["decision_id"][-3:], h["field"][:22], h["share_of_the_quotation"], h["whole"]) for h in x["in_rows"][:2]])
