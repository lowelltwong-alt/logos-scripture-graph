"""Write the second version of the end-review item Acts-ROWS-083 and the fourth list of row statements called false (ruling R288, points 1, 3 and 4). Every quotation is copied from the row or a reader's own report.
usage (from sp_durable): gen_item083_v2.py OUT_ITEM.jsonl OUT_LIST.json"""
import hashlib, json, sys
from pathlib import Path
oi, ol = map(Path, sys.argv[1:3]); U = "M8-Acts-083"
for p in (oi, ol):
    if p.exists(): sys.exit("REFUSED: %s exists" % p)
def load(rel): b = Path(rel).read_bytes(); return json.loads(b.decode("utf-8")), hashlib.sha256(b).hexdigest()
def need(c, w):
    if not c: sys.exit("REFUSED: " + w)
O = "Acts/fable_end_review/routed_items.confirm_cr5.v1.jsonl"; it, od = load(O); need(od.startswith("3f3009181a0e"), "the item file is not the one this was written for")
L, ld = load("Acts/fix_pass/row_statements_called_false.v3.json"); need(ld.startswith("d698b37d58f0"), "the list is not v3")
row = [json.loads(l) for l in Path(L["rows_file"]).read_text(encoding="utf-8").splitlines() if '"%s"' % U in l]; need(len(row) == 1, "row"); row = row[0]
R = "Acts/decision_trail/readers/"
k, kd = load(R + "K35/record_check_K35.json"); s, sd = load(R + "RS/review_sonnet.json"); f, fd = load(R + "RF/review_fable.json"); c, cd = load("Acts/fix_pass/confirm/v5_neighbours/CR5/confirm_CR5.json"); ci, _ = load("Acts/fix_pass/confirm/v5_neighbours/items_CR5.json")
K = k["row_statements_false"]; need(len(K) == 2 and all(x["decision_id"] == U for x in K), "K35's list")
def of(x): return next((i, r) for i, r in enumerate(x["rows"]) if r["decision_id"] == U)
si, sr = of(s); fi, fr = of(f)
F1, F2 = "boundary_rationale", "strongest_rejected_alternative"
for q, fld in zip(K, (F1, F2)): need(row[fld].count(q["text"]) == 1, "K35's words not found once in %s" % fld)
n = next(x["n"] for x in ci["items"] if x["row"] == U and K[1]["text"] in x["text"]); full = next(x["text"] for x in ci["items"] if x["n"] == n); need(full in row[F2], "CR5's sentence")
j, cv = next((i, x) for i, x in enumerate(c["statements"]) if x["n"] == n); need(cv["verdict"] == "TRUE", "CR5's verdict"); need("does not" not in cv["reason"], "CR5")
fc = next((i, x) for i, x in enumerate(fr["checked"]) if x["claim"].startswith("15:41 continues"))
def src(rel, sha, path): return {"file": "sp_durable/" + rel, "sha256": sha, "path": path}
W = {"K35": k["reviewer_model"], "RS": s["reviewer_model"], "RF": f["reviewer_model"], "CR5": c["reviewer_model"]}
rk, rs, rf, rc = R + "K35/record_check_K35.json", R + "RS/review_sonnet.json", R + "RF/review_fable.json", "Acts/fix_pass/confirm/v5_neighbours/CR5/confirm_CR5.json"
def rec(who, verdict, fld, sent, verse, why, source): return {"reader": who, "reader_model": W[who], "verdict": verdict, "field": fld, "sentence": sent, "verse": verse, "reason": why, "source": source}
fclaim = "%s: %s" % (fc[1]["claim"].rstrip("."), fc[1]["words"]) if fc[1]["claim"].rstrip(".") not in fc[1]["words"] else fc[1]["words"]
words = it["reader_words"] + [
    rec("K35", "FALSE", F1, K[0]["text"], "15:41", K[0]["why"], src(rk, kd, "/row_statements_false/0")),
    rec("RS", "said the same", F1, K[0]["text"], "15:41", sr["strongest_rival"], src(rs, sd, "/rows/%d/strongest_rival" % si)),
    rec("K35", "FALSE", F2, K[1]["text"], "15:40", K[1]["why"], src(rk, kd, "/row_statements_false/1")),
    rec("RF", "said nearly the same", F2, K[1]["text"], "15:41", fr["strongest_rival"], src(rf, fd, "/rows/%d/strongest_rival" % fi)),
    rec("RF", "borne out", F2, K[1]["text"], "15:41", fclaim, src(rf, fd, "/rows/%d/checked/%d" % (fi, fc[0]))),
    rec("RS", "said nearly the same", F2, K[1]["text"], "15:41", sr["strongest_rival"], src(rs, sd, "/rows/%d/strongest_rival" % si)),
    rec("CR5", "TRUE", F2, full, "15:41", cv["reason"], src(rc, cd, "/statements/%d" % j))]
def cut(t, a): need(t.count(a) == 1, "words not found once: " + a); return a
CR = it["reader_words"][0]
what = ("Two points of wording in the passage's own reasons, not a question about its edges. FIRST, at 15:41. In its reason for the end the writer says: “%s” Confirm reader CR5 (%s) could not decide whether the last part is true: “%s” CR5 did not call it false, and found both edges of the passage right. Record reader K35 (%s) calls “%s” false: “%s” The Sonnet reader of round 1 (%s) gave the same reason against the rival cut: “%s”. "
        "SECOND, at 15:40. In its words on the rival it refused the writer says: “%s” K35 calls “%s” false: “%s” The Fable reader of round 1 (%s) used nearly the writer's words: “%s”, and wrote of its check: “%s”. The Sonnet reader of round 1 did too: “%s”. CR5 called the writer's sentence true: “%s” "
        "Neither point is settled here. The row is closed: its words stay as they are and no break changes. The passage's entry carries the corrections in K35's words. For the end review: does Paul at 15:41 do what 15:36 had proposed, or only begin on it? And is “the same unnamed subject” a true way to join 15:41 to 15:40, which names Paul?") % (
    CR["sentence"], W["CR5"], CR["reason"], W["K35"], K[0]["text"], K[0]["why"], W["RS"], cut(sr["strongest_rival"], "fulfils the 15:36 proposal"),
    full, K[1]["text"], K[1]["why"], W["RF"], cut(fr["strongest_rival"], "15:41 runs on with the unnamed subject of 15:40 and no onset"), fclaim, cut(sr["strongest_rival"], "15:41 has the same unnamed subject as 15:40"), cv["reason"])
new = dict(it, verse="15:41; 15:40", field=F1 + "; " + F2, what=what, reader_words=words)
new["set_right_in_the_entry_by"] = ["K35-01", "K35-02"]
new["note"] = "CR5 and K35 read the row after the last fix round (OW-40). The coordinating session's rulings R285 and R288 say that the row stays as it is and that this item carries the readers' own words. The item as first filed is kept beside this file, as .pre_%s." % od[:12]
new["routed_by"] = "R285 and R288 (the coordinating session)"
need(new["status"] == "open" and new["decision_ids"] == [U] and new["id"] == "Acts-ROWS-083", "head of the item")
oi.write_bytes((json.dumps(new, ensure_ascii=False) + "\n").encode("utf-8"))
ent = json.loads(Path("Acts/disputes.json").read_text(encoding="utf-8"))["entries"]; e = next(x for x in ent if x["decision_id"] == U)
def at(o, t, p=""):
    if isinstance(o, str): return [p] if t in o else []
    q = o.items() if isinstance(o, dict) else enumerate(o) if isinstance(o, list) else []
    return [y for a, b in q for y in at(b, t, (p + "/" if p else "") + str(a))]
g = {x["decision_id"]: x["grade"] for x in k["grades"]}[U]
for q, fld, by in zip(K, (F1, F2), ("K35-01", "K35-02")):
    L["items"].append({"reader": "K35", "decision_id": U, "grade_by_that_reader": g, "row_field": fld, "statement": q["text"], "why_the_reader_calls_it_false": q["why"], "verse": q["verse"], "quoted_in_the_entry_at": [p for p in at(e, q["text"]) if p.startswith("positions/")], "set_right_in_the_drafted_entry_by": [by], "report": rk})
need(set(L["items"][-1]) <= set(L["items"][-3]) , "form of the list")
a = L["also_called_false_in_a_finding"]; st = lambda X: {(x["decision_id"], x["statement"]) for x in X}; di = lambda X: {x["decision_id"] for x in X}
old = json.loads(Path("Acts/fix_pass/row_statements_called_false.v3.json").read_text(encoding="utf-8"))
need((len(old["items"]), len(st(old["items"])), len(di(old["items"])), len(st(old["items"] + a)), len(di(old["items"] + a))) == tuple(old[x] for x in ("marks", "statements", "passages", "statements_with_those_in_findings", "passages_with_those_in_findings")), "this way of counting does not give v3's own figures")
L.update(marks=len(L["items"]), statements=len(st(L["items"])), passages=len(di(L["items"])), statements_with_those_in_findings=len(st(L["items"] + a)), passages_with_those_in_findings=len(di(L["items"] + a)))
L["what"] = old["what"].replace("(ruling R253, point 2)", "(rulings R253, point 2, and R288, point 1)"); need(L["what"] != old["what"], "what")
L["drafted_corrections"] = "in Acts/disputes.json; the answers to each finding in Acts/decision_trail/record_answers.v1.json, .v2.json and .v4.json"
ol.write_bytes((json.dumps(L, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print("item", hashlib.sha256(oi.read_bytes()).hexdigest(), "words", len(words)); print("list", hashlib.sha256(ol.read_bytes()).hexdigest(), {x: L[x] for x in ("marks", "statements", "passages", "statements_with_those_in_findings", "passages_with_those_in_findings")}); print(what); print(L["items"][-2:])
