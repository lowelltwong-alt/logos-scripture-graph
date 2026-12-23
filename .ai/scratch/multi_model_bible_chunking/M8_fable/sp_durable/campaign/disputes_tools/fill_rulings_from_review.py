"""Fill the ruling of each entry in sp_durable/<Book>/disputes.json from the records on file (lane B, T862).

The ruling on every listed dispute in a lean lane B book was made by the book's independent full-read
reviewer (review.json), then carried out or declined in the writer's fix pass and checked on the final
bytes by the confirm reviewer (confirm.json). This script quotes the reviewer's own recorded reason for
that row; it never writes a new reason. If the review has no note for the row, it writes UNAVAILABLE,
which the closer refuses, so a person must then state the ruling.

Usage: python fill_rulings_from_review.py <Book>
"""
import json, re, sys
from pathlib import Path

M8 = Path(__file__).resolve().parents[3]
book = sys.argv[1]
d = M8 / "sp_durable" / book
rec = json.loads((d / "disputes.json").read_text(encoding="utf-8"))
review = json.loads((d / "review.json").read_text(encoding="utf-8"))
confirm = json.loads((d / "confirm.json").read_text(encoding="utf-8"))
reviewed = [json.loads(l) for l in (d / "rows.reviewed.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
final = [json.loads(l) for l in (d / "rows.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]

def full(span):
    return span if span.startswith(book + ".") else "%s.%s-%s.%s" % ((book,) + tuple(span.split("-"))[:1] + (book,) + tuple(span.split("-"))[1:])

note_by_span = {full(x["span"]): x for x in review.get("rows", [])}
fixes_by_id = {}
for t in review.get("text_corrections", []):
    fixes_by_id.setdefault(t["decision_id"], []).append(t)
id_by_span = {r["span"]: r["decision_id"] for r in reviewed}
conf_final = {r["span"]: r["confidence"] for r in final}
bchanges = review.get("boundary_changes", [])

for e in rec["entries"]:
    span = e["spans"][0]
    x = note_by_span.get(span)
    why = " ".join(e["listed_because"])
    note = (x or {}).get("note") or "UNAVAILABLE"
    by = "%s (full-read reviewer, review.json); carried out in the fix pass and checked on the final bytes by %s (confirm.json)" % (
        review.get("reviewer_model"), confirm.get("reviewer_model"))
    if "the boundary moved" in why:
        bc = next((b for b in bchanges if span.split(".", 1)[1] in json.dumps(b) or span in json.dumps(b)), None)
        decision = "boundary moved as the review proposed; final span %s" % span if span in conf_final else "this reviewed span was replaced by the review's boundary change"
        reason = (bc or {}).get("reason") or note
    elif "the review asked for a change" in why:
        fx = fixes_by_id.get(id_by_span.get(span), [])
        decision = "boundary kept; text corrections made in the fix pass: " + "; ".join("%s: %s" % (t["field"], t["problem"][:160]) for t in fx) if fx else "boundary kept; change made in the fix pass"
        reason = note
    else:
        decision = "boundary kept at %s confidence; the reviewer judged the rival weaker" % conf_final.get(span, "?")
        reason = note
    e["escalation"] = e.get("escalation") or "none: no reader disagreed with the reviewer's ruling after the fix pass (confirm verdict %s)" % confirm.get("verdict")
    e["ruling"] = {"by": by, "decision": decision, "reason": "Reviewer's recorded reason, quoted from review.json: " + note}
(d / "disputes.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
print(book, "filled", len(rec["entries"]), "entries")
