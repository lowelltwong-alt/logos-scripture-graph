"""R178 (ORCHESTRATOR_RULINGS.md): carry every question in a blind reader's own end_review list to the book's end-review list, by script, byte for byte.
The orchestrating session, 2026-12-22: all 113 of Matthew's, the 14 prose parse differences included (no exemption; RS q30 also asks about 21:41/21:42).
Reads the index session's r178_questions.jsonl for the book's lines, and checks each one against the reader's own file before writing it:
the file's sha256 (raw or LF bytes) equals the list's; the question's words, taken the way check_minimum_trail.py takes them (what, else question,
else note; or the item itself if a string), equal the list's words byte for byte; the item isn't a parse difference by the generator's rule;
every decision id stands in the final rows. Any mismatch stops the run and nothing is written.
usage: gen_r178_addendum.py SP BOOK R178_QUESTIONS.jsonl FINAL_ROWS(rel to SP/BOOK) OUT.jsonl (create-only)"""
import hashlib, json, re, sys
from pathlib import Path
SP, book, lst, final, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), sys.argv[4], Path(sys.argv[5]); B = SP / book
lsha = hashlib.sha256(lst.read_bytes()).hexdigest(); pre = "sp_durable/%s/" % book
Q = [json.loads(l) for l in lst.read_text(encoding="utf-8").splitlines() if l.strip()]; Q = [q for q in Q if q["book"] == book]
rows = {json.loads(l)["decision_id"] for l in (B / final).read_text(encoding="utf-8").splitlines() if l.strip()}
files, items, prose = {}, [], 0
for q in Q:
    assert q["reader_file"].startswith(pre) and q["final_rows"] == pre + final, q["reader_file"]; rel = q["reader_file"][len(pre):]
    if rel not in files:
        raw = (B / rel).read_bytes(); files[rel] = (raw, json.loads(raw.decode("utf-8")), {hashlib.sha256(raw).hexdigest(), hashlib.sha256(raw.replace(b"\r\n", b"\n")).hexdigest()})
    raw, d, dig = files[rel]; assert q["reader_sha256"] in dig, ("reader file changed", rel)
    e = d["end_review"][q["question"] - 1]; t = e if isinstance(e, str) else " ".join(str(v) for v in e.values())
    assert not (isinstance(e, dict) and ("rule" in e or "rp_parse" in e or "sbl_parse" in e) or re.search(r"parse an identical form", t)), ("exempt by rule", rel, q["question"])
    w = e if isinstance(e, str) else next((e[k] for k in ("what", "question", "note") if isinstance(e.get(k), str) and e[k].strip()), "")
    assert w and w == q["words"], ("words differ", rel, q["question"]); assert q["decision_ids"] and set(q["decision_ids"]) <= rows, ("ids", rel, q["question"])
    who = rel.split("/")[-2]; prose += bool(q["parse_difference_in_prose_only"])
    items.append({"schema": "m8_fable_end_review_item.v1", "book": book, "id": "R178-%s-q%02d" % (who, q["question"]),
                  "from": "the blind reader %s's own end_review list, question %d" % (who, q["question"]), "ruling": "route_to_fable",
                  "decision": "Carried to the end review under R178, the reader's words byte for byte under order; not answered here.",
                  "order": w, "source": {"path": rel, "sha256": q["reader_sha256"]}, "question": q["question"], "verse": q["verse"], "status": "open",
                  "decision_ids": q["decision_ids"], "parse_difference_in_prose_only": q["parse_difference_in_prose_only"],
                  "routed_by": "R178, by script gen_r178_addendum.py from r178_questions.jsonl sha256 %s (the index session's list; every line checked against the reader's file)" % lsha})
assert len({i["id"] for i in items}) == len(items)
with out.open("x", encoding="utf-8", newline="\n") as f:
    for i in items: f.write(json.dumps(i, ensure_ascii=False) + "\n")
print(json.dumps({"book": book, "items": len(items), "by_reader": {r: sum(1 for i in items if i["source"]["path"] == r) for r in files}, "prose_parse_differences_carried": prose, "list_sha256": lsha[:12]}))
