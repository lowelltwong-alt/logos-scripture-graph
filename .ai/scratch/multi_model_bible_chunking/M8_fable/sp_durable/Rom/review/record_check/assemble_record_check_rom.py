"""Check one record reader's two answer files (Romans, KR1-KR8) and write its report. Made on the model of Acts/fix_pass/tools/assemble_record_check_acts.py.
It refuses unless every passage has one grade, every record one verdict, every quoted text stands where the reader says, and every fault is a finding with the words to put there.
usage: assemble_record_check_rom.py --todo todo_KR1.json --packet DIR --dir OUT --attempt ID --out record_check_KR1.json"""
import argparse, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser(); [ap.add_argument("--" + x, required=True) for x in ("todo", "packet", "dir", "attempt", "out")]; a = ap.parse_args()
bad = []; T = json.loads(Path(a.todo).read_text(encoding="utf-8")); P, O, K = Path(a.packet), Path(a.dir), T["reader"]; MODEL = "claude-sonnet-5-6"; sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
sq = lambda s: re.sub(r"\s+", " ", str(s).replace("\n~", "").replace('\\"', '"').replace("\\n", " ")).strip()  # noqa: E731    the files wrap long lines, and the views print quotation marks escaped
said = lambda s, n=5: isinstance(s, str) and len(s.split()) >= n  # noqa: E731
WHERE = ("reasons", "title", "listed_because", "rival", "positions", "escalation", "ruling/by", "ruling/decision", "ruling/reason", "ruling/evidence", "before_after", "outcome", "still_open", "would_change_it", "story"); txt = {}; ansh = {}
for f, h in T["files"].items():
    b = (P / f).read_bytes(); txt[f] = b.decode("utf-8")
    if sha(b) != h: bad.append("%s is not at its packet digest" % f)
pb = (P / ("program_%s.json" % K)).read_bytes(); assert sha(pb) == T["program_sha256"], "the program's own file is not at its digest"; PR = json.loads(pb.decode("utf-8"))
reasons = txt["%s_reasons.md" % K]; block = {m[1]: sq(m[0]) for m in re.finditer(r"(?ms)^## (W\d-\d{3}), .*?(?=^## W\d-\d{3}, |\Z)", reasons)}; REC = {e["record_no"]: e for e in T["records"]}


def load(n, keys):
    p = O / n
    if not p.is_file(): bad.append("%s is missing" % n); return {k: [] for k in keys}
    b = p.read_bytes(); ansh[n] = sha(b)
    try: d = json.loads(b.decode("utf-8-sig"))
    except ValueError as e: bad.append("%s is not JSON: %s" % (n, e)); return {k: [] for k in keys}
    if d.get("reviewer_model") != MODEL: bad.append("%s: reviewer_model must be %s" % (n, MODEL))
    for k in keys:
        if not isinstance(d.get(k), list) or not all(isinstance(x, dict) for x in d[k]): bad.append("%s: %s must be a list of objects, [] if there are none" % (n, k)); d[k] = []
    return d


g = load("G.json", ("grades",)); e = load("E.json", ("records", "findings", "row_statements_false", "boundary_wrong", "new_sentences", "choices")); F = {}
for x in e["findings"]:
    at = "finding %s" % x.get("id"); n, k = x.get("record_no"), x.get("decision_id"); w = x.get("where")
    if not re.fullmatch(K + r"-\d\d", str(x.get("id"))) or x["id"] in F: bad.append("%s: ids are %s-01, %s-02 and so on, each once" % (at, K, K))
    F[str(x.get("id"))] = x
    if w not in WHERE: bad.append("%s: where must be one of %s" % (at, ", ".join(WHERE))); continue
    if x.get("kind") not in ("false", "missing", "thin"): bad.append("%s: kind must be false, missing or thin" % at)
    if not said(x.get("why")) or not said(x.get("record"), 1): bad.append("%s: it needs why (a sentence) and record (whose words or which verse shows it)" % at)
    only1 = k in T["step_1_only"]
    if k not in T["ids"]: bad.append("%s: %s is not one of your passages" % (at, k)); continue
    if only1 and (n is not None or w != "reasons"): bad.append("%s: %s has step 1 only: record_no null, where reasons" % (at, k)); continue
    if not only1 and (n not in REC or k not in REC[n]["shown_in"]): bad.append("%s: record %s is not a record shown under %s" % (at, n, k)); continue
    hay = [block.get(k, "")] if w == "reasons" else [sq(s) for s in PR["entries"][str(n)].get(w, [])]
    if x.get("kind") != "missing" and (not sq(x.get("text", "")) or not any(sq(x["text"]) in h for h in hay)): bad.append("%s: text does not stand word for word in %s of %s: %s" % (at, w, "record %s" % n if w != "reasons" else k, sq(x.get("text", ""))[:80]))
    if not isinstance(x.get("fixes"), list) or not x["fixes"]: bad.append("%s: it has no fixes" % at)
    for y in x.get("fixes") if isinstance(x.get("fixes"), list) else []:
        if not isinstance(y, dict) or "old" not in y or not said(y.get("new"), 1): bad.append("%s: a fix gives old (empty if nothing is replaced) and new" % at); continue
        if w == "reasons" and y["old"]: bad.append("%s: the passages are closed: old stays empty, and new is what the record's ruling/reason should say" % at)
        if w != "reasons" and y["old"] and not any(sq(y["old"]) in h for h in hay): bad.append("%s: old does not stand word for word in %s of record %s: %s" % (at, w, n, sq(y["old"])[:80]))
if [x.get("decision_id") for x in g["grades"]] != T["ids"]: bad.append("G.json: one grade for each passage, in this order: %s" % " ".join(T["ids"]))
for x in g["grades"]:
    k = x.get("decision_id"); at = "G.json %s" % k; f = F.get(str(x.get("finding")))
    if x.get("grade") not in ("real", "thin", "false") or not said(x.get("why"), 8): bad.append("%s: grade is real, thin or false, with a why of a full sentence" % at)
    if not isinstance(x.get("seam_words"), list) or not x["seam_words"]: bad.append("%s: seam_words is a list with the words you judged by" % at)
    for q in x["seam_words"] if isinstance(x.get("seam_words"), list) else []:
        if not sq(q) or not (sq(q).lower() in block.get(k, "").lower() or sq(q).lower() in sq(txt["%s_text.md" % K]).lower()): bad.append("%s: seam words stand neither in its reasons nor in the text file: %s" % (at, str(q)[:60]))
    if x.get("grade") != "real" and (not f or f.get("decision_id") != k or f.get("where") != "reasons"): bad.append("%s: a grade of thin or false needs its finding in E.json, with where reasons" % at)
    if x.get("grade") == "real" and any(y.get("decision_id") == k and y.get("where") == "reasons" for y in F.values()): bad.append("%s: graded real, but a finding calls its reasons %s" % (at, "at fault"))
if [x.get("record_no") for x in e["records"]] != list(REC): bad.append("E.json: records must hold one verdict for each record, in this order: %s" % " ".join(map(str, REC)))
for x in e["records"]:
    n = x.get("record_no"); at = "E.json record %s" % n; mine = {i for i, y in F.items() if y.get("record_no") == n and y.get("where") != "reasons"}; st = {i for i in mine if F[i].get("where") == "story"}
    for w, z in (("entry", mine - st), ("story", st)):
        if x.get(w) not in ("true", "false", "incomplete"): bad.append("%s: %s must be true, false or incomplete, as a word in quotation marks" % (at, w))
        elif (x[w] == "true") == bool(z): bad.append("%s: %s is %s, but it has %d findings" % (at, w, x[w], len(z)))
    if type(x.get("statements_checked")) is not int or x["statements_checked"] < 1: bad.append("%s: statements_checked must be a count" % at)
    if not said(x.get("note"), 4): bad.append("%s: note says what you looked up" % at)
for x in e["row_statements_false"]:
    if not sq(x.get("text", "")) or sq(x["text"]) not in block.get(str(x.get("decision_id")), "\0") or not said(x.get("why")): bad.append("E.json: a row statement is not quoted word for word from its passage, or has no why: %s" % sq(x.get("text", ""))[:60])
for x in e["boundary_wrong"]:
    if x.get("decision_id") not in T["ids"] or not said(x.get("why")) or not x.get("verse"): bad.append("E.json: boundary_wrong needs one of your passages, the verse and a why")
if [x.get("n") for x in e["new_sentences"]] != list(range(1, T["new_sentences"] + 1)): bad.append("E.json: new_sentences must answer 1 to %d, in order" % T["new_sentences"])
for x in e["new_sentences"]:
    if x.get("verdict") not in ("true", "false", "cannot tell") or not said(x.get("why"), 4): bad.append("E.json: new sentence %s: verdict is true, false or cannot tell, with a why" % x.get("n"))
    if x.get("verdict") == "false" and not said(x.get("should_say"), 1): bad.append("E.json: new sentence %s is false, so give should_say" % x.get("n"))
want = ["confidence", "type"] if "W5-009" in T["joined"] else []
if [x.get("choice") for x in e["choices"]] != want: bad.append("E.json: choices must hold %s" % (want or "nothing: []"))
for x in e["choices"]:
    if x.get("verdict") not in ("right", "wrong", "cannot tell") or not said(x.get("why"), 8) or (x.get("verdict") == "wrong" and not said(x.get("should_be"), 1)): bad.append("E.json: choice %s: verdict is right, wrong or cannot tell, with a why; if wrong, should_be" % x.get("choice"))
if bad: print("REFUSED: %d" % len(bad)); print("\n".join(bad[:40])); sys.exit(1)
c = lambda v: sum(x["grade"] == v for x in g["grades"])  # noqa: E731
REST = {k: e[k] for k in ("row_statements_false", "boundary_wrong", "new_sentences", "choices")}; ok = not (F or REST["row_statements_false"] or REST["boundary_wrong"] or any(x["verdict"] != "true" for x in REST["new_sentences"]) or any(x["verdict"] != "right" for x in REST["choices"]))
marks = [{"decision_id": k, "record_no": x["record_no"], "record_covers": REC[x["record_no"]]["spans"], **{q: x[q] for q in ("entry", "story", "statements_checked", "note")}, "findings": [i for i, y in F.items() if y.get("record_no") == x["record_no"] and y["where"] != "reasons"]} for x in e["records"] for k in REC[x["record_no"]]["shown_in"]]     # one verdict for a record, written out under each passage it stands under
d = {"schema": "m8_record_check.v1", "book": "Rom", "reader": K, "attempt_id": a.attempt, "reviewer_model": MODEL, "rows_sha256": T["rows_sha256"], "disputes_sha256": T["disputes_sha256"], "index_sha256": T["index_sha256"], "viewer_sha256": T["viewer_sha256"], "verdict": "pass" if ok else "fail",
     "counts": {"decisions": len(g["grades"]), "real": c("real"), "thin": c("thin"), "false": c("false"), "records": len(e["records"]), "findings": len(F)}, "grades": g["grades"], "records": marks, "findings": list(F.values()), **REST, "answers_sha256": ansh, "assembled_by": "Rom/review/record_check/assemble_record_check_rom.py"}
b = (json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); Path(a.out).write_bytes(b)
print(json.dumps({"status": "WRITTEN", "sha256": sha(b), "verdict": d["verdict"], **d["counts"], "entries_not_true": [x["record_no"] for x in e["records"] if x["entry"] != "true"], "stories_not_true": [x["record_no"] for x in e["records"] if x["story"] != "true"], "new_sentences_not_true": [x["n"] for x in e["new_sentences"] if x["verdict"] != "true"]}))
