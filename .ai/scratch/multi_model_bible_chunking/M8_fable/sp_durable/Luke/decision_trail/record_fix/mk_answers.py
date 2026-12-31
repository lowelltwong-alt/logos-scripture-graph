"""Every finding of the record readers, in their own words, with what was done about it. usage, from SP: mk_answers.py READERS_DIR EDITS.json OLD_DISPUTES NEW_DISPUTES OUT K1,K2,K3"""
import hashlib, json, sys
J = lambda p: json.load(open(p, encoding="utf-8")); sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()  # noqa: E731
RD, ED, OLD, NEW, OUT, KS = sys.argv[1:7]; edits = J(ED); by = {}
for e in edits:
    for q in e["because"].split(", "): by.setdefault(q, []).append(e["n"])
A, B = ({e["decision_id"]: e for e in J(p)["entries"]} for p in (OLD, NEW)); LEFT = "The packet this reader had left it out."
NOT = {"K1-12": ("the confirm reader did give that reason", "Luke/review/r1/confirm_v3/C1/D03.json, the answer at 3:23: \"a new form, same Jesus\"", LEFT),
       "K2-11": ("two Sonnet sittings did read this passage, the first of them in part", "Luke/decision_trail/readers/RS/partial_reads.v1.json", LEFT),
       "K2-14": ("the writer did say it, in the row's notes", "Luke/close/rows_final.v5.jsonl, M8-Luke-051, device_notes", LEFT), "K2-25": ("the writer did say it, in the row's notes", "Luke/close/rows_final.v5.jsonl, M8-Luke-058, device_notes", LEFT),
       "K3-25": ("the story was right: the note gives no reason from the text. The reader rightly saw that story and record did not agree; the record's stock sentence was the wrong side, and it has been corrected", "Luke/close/rows_final.v5.jsonl, M8-Luke-116, device_notes", LEFT),
       "K3-26": ("the story was right: the note gives no reason from the text. The reader rightly saw that story and record did not agree; the record's stock sentence was the wrong side, and it has been corrected", "Luke/close/rows_final.v5.jsonl, M8-Luke-117, device_notes", LEFT)}
GEN = {"K1-05", "K1-07", "K1-17", "K1-20", "K3-01", "K3-02", "K3-09"}; ALSO = {"K1-19", "K1-25", "K3-08"}; out = []; n = {}
def val(e, w):
    for p in w.split("/"): e = e[p]
    return e
for k in KS.split(","):
    d = J("%s/record_%s/record_check_%s.json" % (RD, k, k))
    for x in d["findings"]:
        q, w = x["id"], x["where"]; r = {"id": q, "reader": k, "decision_id": x["decision_id"], "where": w, "kind": x["kind"], "reader_said": {"text": x["text"], "record": x["record"], "why": x["why"], "fixes": x["fixes"]}}
        if q in NOT: r.update(answer="not_followed", reason=NOT[q][0] + ".", source=NOT[q][1], packet=NOT[q][2])
        elif q in GEN: r.update(answer="followed", how="the script that builds the entries was corrected: a question that names several passages now shows on each of them, and the list says where a reader could go either way")
        elif q in by:
            same = all(any(e["n"] in by[q] and e["new"] == f["new"] for e in edits) for f in x["fixes"]); r.update(answer="followed", how="in the reader's own words" if same else "in other words", edits=by[q])
            if q in ALSO: r["how"] += ", and the script that builds the entries was corrected"
        else: sys.exit("no answer for " + q)
        if q in NOT and k == "K3": pass
        if w != "reasons" and r["answer"] == "followed":
            a, b = val(A[x["decision_id"]], w), val(B[x["decision_id"]], w); assert a != b, (q, "nothing changed at", w)
        out.append(r); n[(k, r["answer"], x["kind"])] = n.get((k, r["answer"], x["kind"]), 0) + 1
doc = {"schema": "m8_record_answers.v1", "book": "Luke", "disputes_read_sha256": sha(OLD), "disputes_corrected_sha256": sha(NEW), "answered_by": "claude-opus-5-5, the orchestrating session", "note": "The readers' reports stand unchanged beside this file. K1, K2 and K3 read the first version. Their packets left out each passage's own notes, the first confirm readers' reasons and the note on the part-read of M8-Luke-049; that is the packet's fault and not the readers'.", "findings": out, "edits": edits}
open(OUT, "w", encoding="utf-8", newline="\n").write(json.dumps(doc, ensure_ascii=False, indent=1) + "\n"); print(len(out), "findings answered"); [print(k, v) for k, v in sorted(n.items())]
