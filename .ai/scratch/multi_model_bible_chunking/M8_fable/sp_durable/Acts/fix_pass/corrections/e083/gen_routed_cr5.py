"""File the one statement confirm reader CR5 could not decide (M8-Acts-083) in the end-review list. Yes to filing it: ruling R285. The row does not change.
Every quoted word is copied from CR5's own answer and paper. usage (from sp_durable): gen_routed_cr5.py OUT.jsonl   (create-only)"""
import hashlib, json, re, sys
from pathlib import Path
A, I, F, S = "Acts/fix_pass/confirm/v5_neighbours/CR5/confirm_CR5.json", "Acts/fix_pass/confirm/v5_neighbours/items_CR5.json", "Acts/fix_pass/applied/rows_after_fix_lanes.v3.jsonl", "Acts/book_strategy_Acts.md"
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()   # noqa: E731
a, it = J(A), J(I)["items"]; rows = {r["decision_id"]: r for r in map(json.loads, Path(F).read_text(encoding="utf-8").splitlines())}
if J(I)["rows_sha256"] != sha(F): sys.exit("REFUSED: CR5's paper isn't of these rows")
un = [(n, s, i) for n, (s, i) in enumerate(zip(a["statements"], it)) if s["verdict"] == "UNSURE"]
if [s["n"] for _, s, _ in un] != ["S048", "S057"] or any(s["n"] != i["n"] for s, i in zip(a["statements"], it)): sys.exit(f"REFUSED: other statements undecided than S048 and S057: {[s['n'] for _, s, _ in un]}")
if un[0][2]["field"] != "unit_type" or rows[un[0][2]['row']]["unit_type"] not in re.split(r"[;:. ]+", next(x for x in Path(S).read_text(encoding="utf-8").splitlines() if x.startswith("- **For rows:**"))): sys.exit("REFUSED: S048 isn't settled by the strategy file's list of unit types")
n, s, i = un[1]; d, f, w = i["row"], i["field"], i["text"]
if d != "M8-Acts-083" or w not in rows[d][f]: sys.exit("REFUSED: the statement isn't in the row's field as quoted")
item = {"id": "Acts-ROWS-083", "book": "Acts", "kind": "wording", "decision_ids": [d], "verse": "15:41", "field": f, "status": "open",
        "what": f"A point of wording in the passage's own reasons, not a question about its edges. In its reason for the end the writer says: “{w}” Confirm reader CR5 ({a['reviewer_model']}) could not decide whether the last part is true: “{s['reason']}” The reader did not call it false, and found both edges of the passage right. The row is closed: its words stay as they are and no break changes. For the end review: does Paul at 15:41 do what 15:36 had proposed, or only begin on it?",
        "reader_words": [{"reader": "CR5", "reader_model": a["reviewer_model"], "verdict": s["verdict"], "field": f, "sentence": w, "verse": "15:41", "reason": s["reason"], "source": {"file": "sp_durable/" + A, "sha256": sha(A), "path": f"/statements/{n}"}}],
        "note": "CR5 read the row after the last fix round (OW-40). The coordinating session's ruling R285 says to file this item with the reader's words and no change to the row.", "routed_by": "R285 (the coordinating session, 2026-12-29)"}
with open(sys.argv[1], "x", encoding="utf-8", newline="\n") as o: o.write(json.dumps(item, ensure_ascii=False) + "\n")
print(json.dumps(item, ensure_ascii=False)); print(sha(sys.argv[1]))
