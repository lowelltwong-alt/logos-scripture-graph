"""Add the last record reader's mark to the list of row statements called false. usage (from sp_durable): mk_rowf3.py OUT.json"""
import copy, hashlib, json, sys
from pathlib import Path
SRC = Path("Acts/fix_pass/row_statements_called_false.v2.json"); d = json.loads(SRC.read_text(encoding="utf-8"))
R = "Acts/decision_trail/readers/K34/record_check_K34.json"; k = json.loads(Path(R).read_text(encoding="utf-8")); G = {g["decision_id"]: g["grade"] for g in k["grades"]}
rows = {json.loads(l)["decision_id"]: json.loads(l) for l in Path(d["rows_file"]).read_text(encoding="utf-8").splitlines()}
ent = {e["decision_id"]: e for e in json.loads(Path("Acts/disputes.json").read_text(encoding="utf-8"))["entries"]}
for x in k["row_statements_false"]:
    twin = [i for i in d["items"] if (i["decision_id"], i["statement"]) == (x["decision_id"], x["text"])]
    if len(twin) != 1: sys.exit("REFUSED: %s: %d earlier marks on the same words" % (x["decision_id"], len(twin)))
    if x["text"] not in str(rows[x["decision_id"]][twin[0]["row_field"]]): sys.exit("REFUSED: the row does not hold the words")
    o = copy.deepcopy(twin[0]); o.update(reader="K34", grade_by_that_reader=G[x["decision_id"]], why_the_reader_calls_it_false=x["why"], verse=x["verse"], report=R)
    o["set_right_in_the_drafted_entry_by"] = [f["id"] for f in k["findings"] if f["decision_id"] == x["decision_id"] and f["where"] in ("reasons", "ruling/reason")]
    o["same_words_as_the_mark_of"] = twin[0]["reader"]; d["items"].append(o)
dig = hashlib.sha256(Path("Acts/disputes.json").read_bytes()).hexdigest()[:12]
d["what"] = "Every statement in the closed rows that a record reader called false. No row has been changed (ruling R253, point 2). Each passage has an item on the end-review list with the reader's words."
d["drafted_corrections"] = "in Acts/disputes.json %s; answers in Acts/decision_trail/record_answers.v1.json and record_answers.v2.json" % dig
d["marks"] = len(d["items"]); d["statements"] = len({(i["decision_id"], i["statement"]) for i in d["items"]}); d["passages"] = len({i["decision_id"] for i in d["items"]})
it = d.pop("items"); d["items"] = it
Path(sys.argv[1]).write_bytes((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(d["marks"], d["statements"], d["passages"], json.dumps(it[-1], ensure_ascii=False)[:700])
