"""build_list.py OUT: the book-level list of late corrections: the first eleven, then the whole-book rulings with their follow-ups applied (replaced and withdrawn entries resolved)."""
import json, sys
from pathlib import Path
H = Path(__file__).resolve().parent; S = H.parent; J = lambda p: json.loads((S / p).read_text(encoding="utf-8"))
d = json.loads((H / "book_corrections.json").read_text(encoding="utf-8")); L = d["corrections"]; assert len(L) == 11
def add(c, src, q): L.append({"n": len(L) + 1, "part": c["part"], "row_id": c["row_id"], "field": c["field"], "old": c["old"], "new": c["new"], "from": [q], "reason": c["reason"], "source": src})
for c in J("lane_WBQ1/ruling_WBQ1_followup.json")["corrections_final"]: add(c, "rev_review_wbq1_a1 follow-up", "Q3")
p = S / "lane_WBQ1/ruling_WBQ1_followup2.json"
if p.is_file():
    for c in J("lane_WBQ1/ruling_WBQ1_followup2.json")["corrections_added"]: add(c, "rev_review_wbq1_a1 follow-up 2", "Q2")
a = J("lane_WBQ2/ruling_WBQ2.json")["corrections_on_draft"]; f = J("lane_WBQ2/ruling_WBQ2_followup.json"); rep = {str(c["replaces"]): c for c in f["corrections_added_or_replaced"] if c.get("replaces")}
num = lambda w: str(w.get("n", w.get("number", w)) if isinstance(w, dict) else w); wd = {num(w) for w in f["corrections_withdrawn"]}
for c in a:
    k = str(c["n"])
    if k in wd: continue
    add(rep.get(k, c), "rev_review_wbq2_a1" + (" follow-up" if k in rep else ""), c["question"])
for c in f["corrections_added_or_replaced"]:
    if not c.get("replaces"): add(c, "rev_review_wbq2_a1 follow-up", "follow-up")
(H / sys.argv[1]).write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(sys.argv[1], len(L), "corrections in", len({c["row_id"] for c in L}), "rows; withdrawn", sorted(wd), "replaced", sorted(rep))
