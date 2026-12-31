"""One end-review item: the seams that the confirm readers C1-C6 called close or open in their own final messages, quoted word for word, with the rows they touch.
usage: confirm_notes_item.py CONFIRM_DIR FINAL_ROWS OUT.jsonl   (create-only)"""
import json, re, sys
from pathlib import Path
D, R = Path(sys.argv[1]), [json.loads(l) for l in open(sys.argv[2], encoding="utf-8")]; SEAM = re.compile(r"\bseams?\b|close call|\bclose\b|weak|my own division|could also|either edge|rests on judgment|\bdoubt\b", re.I)
pt = lambda s: [tuple(map(int, x)) for x in re.findall(r"(\d+):(\d+)", s)]; sp = lambda r: [tuple(map(int, x)) for x in re.findall(r"Matt\.(\d+)\.(\d+)", r["span"])]
notes, ids = [], []
for n in range(1, 7):
    f = D / ("C%d" % n) / "final_message.txt"; t = f.read_text(encoding="utf-8"); d = json.loads(re.search(r"\{.*\}", t, re.S)[0])
    for u in d.get("unresolved_uncertainty", []):
        w = u["what"] if isinstance(u, dict) else u; why = u.get("why_it_matters", "") if isinstance(u, dict) else ""
        if not SEAM.search(w) or not pt(w) or "device_notes" in w: continue  # a note on a sentence's wording is no seam
        notes.append("Confirm reader C%d wrote: \"%s\"%s" % (n, w, (" It added: \"%s\"" % why) if why else "")); ids += [r["decision_id"] for r in R for v in pt(re.sub(r"\b\d+:\d+ parallel", "", w)) if sp(r)[0] <= v <= sp(r)[-1]]  # a verse cited as a parallel is no seam of this note
item = {"schema": "m8_fable_end_review_item.v1", "book": "Matt", "id": "CONFIRM-NOTES-01", "from": "the confirm readers C1 to C6, in their own final messages", "ruling": "route_to_fable",
        "decision": "The rows stand as they are; each reader passed the rows it names here. This question goes to the end review.",
        "order": "Do these seams hold? Each confirm reader passed the rows below, but called these seams close, or said its own division went the other way. Their words: " + " || ".join(notes),
        "source": "; ".join("Matt/review/r1/confirm/C%d/final_message.txt" % n for n in range(1, 7)), "status": "open", "decision_ids": sorted(set(ids))}
Path(sys.argv[3]).open("x", encoding="utf-8", newline="\n").write(json.dumps(item, ensure_ascii=False) + "\n"); print(len(notes), "notes,", len(item["decision_ids"]), "rows"); [print(" ", x[:240]) for x in notes]
