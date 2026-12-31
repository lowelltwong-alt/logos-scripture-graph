"""Corrections to Luke's hand-written entries after the record reader K6, and its answers file. Writes edits.json [{n, id, field, old, new, because}] and answers.json (every finding of K6 in its own words, with what was done).
usage, from SP: mk_edits_v3.py RECORD_CHECK_K6.json OUT_EDITS OUT_ANSWERS DISPUTES_READ"""
import hashlib, json, sys
from pathlib import Path
K, OE, OA, DR = sys.argv[1:5]; d = json.loads(Path(K).read_text(encoding="utf-8")); E, A = [], []
RULE = "under the coordinating session's rule that a boundary neither blind reader drew first gets a full entry and an open question for the end review"
SRC = "ORCHESTRATOR_RULINGS.md of the coordinating session, the line 'Boundaries neither reader drew first: full trail entry and an open question for the end review (Luke 20, Matthew 16, Mark to count).'"
OVER = {"K6-15": "Neither had drawn it first (the Sonnet reader listed it as unsure, the Fable reader gave no mark), and " + RULE + ", a question about it goes there.",
        "K6-16": "Neither reader had drawn that line first (both listed it as unsure), and " + RULE + ", a question about it goes there.",
        "K6-17": "Neither had drawn the line first (both listed 13:5/13:6 as unsure), and " + RULE + ", a question about it goes there.",
        "K6-18": "Neither of them had drawn it before seeing our reasons (both listed it as unsure), and " + RULE + ", a question about it goes there."}
for f in d["findings"]:
    ns = []
    for x in f["fixes"]:
        E.append({"n": len(E) + 1, "id": f["decision_id"][-3:], "field": f["where"], "old": x["old"], "new": OVER.get(f["id"], x["new"]), "because": f["id"]}); ns.append(len(E))
    a = {"id": f["id"], "reader": "K6", "decision_id": f["decision_id"], "where": f["where"], "kind": f["kind"], "reader_said": {k: f[k] for k in ("text", "record", "why", "fixes")}, "answer": "followed", "how": "in other words" if f["id"] in OVER else "in its words", "edits": ns}
    if f["id"] in OVER: a.update(followed_in_part=True, what_stays="that the line goes to the end review because neither reader drew it first stays, for that is the rule; the story now names the rule, where the reader asked it to say that the record gives no reason", source=SRC)
    A.append(a)
O = [{"what": "Entry M8-Luke-049 says Lowell answered the grading question on 2026-12-21; the reader could not confirm it, and its brief still called the question open.", "answer": "The entry is true: Lowell answered at 2026-12-21T19:48:50Z through the coordinating session's question tool (fable_end_review/OWNER_ANSWERS.v1.json, and Q_last.md in the reader's own papers). Point 3 of the reader's brief was out of date, by the orchestrator's fault: it still called the question open. No entry changes."},
     {"what": "The reader could not check RP pilcrow statements, statements that the RP layer is silent at chapter openings, statements about what a packet printed, the G2064 count in M8-Luke-079, the G3340 count in M8-Luke-081, and the Abbott-Smith statement in M8-Luke-102.", "answer": "Left as the reader says: not checked by K6. They are statements in the rows, which the blind readers and the confirm sittings read."},
     {"what": "The reader ran one empty inline Python command against the script-only rule; it read and wrote nothing.", "answer": "Recorded as the reader reported it."}]
U = "UNAVAILABLE: a script searched every field of this passage's row and of both readers' reviews, and none says what would move the edges."
FR = {"060": ("Open question: whether a new speaker on an unchanged road is enough for a unit, or whether 9:51-62 should stand whole (INFERRED).", "The writer put it as an open question: whether a new speaker on an unchanged road is enough for a unit, or whether 9:51-62 should stand whole."),
      "128": ("The end review is asked if a quarrel inside running table talk is enough to start a unit at 22:24, when the formula there opens no parent (INFERRED).", "The writer put it to the end review as a question: whether a quarrel inside running table talk is enough to start a unit at 22:24, when the formula there opens no parent.")}
for k, (q, new) in FR.items(): E.append({"n": len(E) + 1, "id": k, "field": "would_change_it", "old": U, "new": new, "because": "FR-" + k})
READ = {k: "none found on a full reading" for k in ("004", "014", "052", "080", "087", "090", "091", "107", "125", "127", "131", "135")}
READ.update({k: "found, as a question rather than a condition in the text: device_notes, '%s'" % q for k, (q, _) in FR.items()}); READ["064"] = "found by K6 (K6-13): device_notes, 'Were he said to be answering the blessing of 10:23-24, he would go with it (INFERRED).'"
FULL = {"why": "K6 proved one entry false that claimed, after a keyword search, that nothing in a row or its reviews says what would move the edges (064), the second such claim after 061. On the coordinating session's order the orchestrator read by eye every text field of the rows of all 15 entries with that sentence, and both blind readers' reviews: rationale, evidence, rival, signals, device notes, and the reviews' verdict, rival, note and checked claims.", "by": "claude-opus-5-5, the orchestrating session", "result": {"M8-Luke-" + k: v for k, v in sorted(READ.items())}, "edits": [e["n"] for e in E if e["because"].startswith("FR-")]}
o = {"schema": "m8_record_answers.v3", "book": "Luke", "disputes_read_sha256": hashlib.sha256(Path(DR).read_bytes()).hexdigest(), "answered_by": "claude-opus-5-5, the orchestrating session", "note": "K6 read the third version, with each passage's own notes. Its report stands unchanged beside this file. The answers to K1 to K5 are in record_answers.v1.json and v2.", "findings": A, "readers_other_remarks": O, "edits": E, "full_reading_of_the_absence_claim": FULL}
Path(OE).write_text(json.dumps(E, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); Path(OA).write_text(json.dumps(o, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print(len(A), "findings;", len(E), "edits;", sum(x.get("followed_in_part", False) for x in A), "followed in part; not followed", sum(x["answer"] != "followed" for x in A))
