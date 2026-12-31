"""The end-review list against the final rows. (1) Each R40 record quotes sentences that had to go; where none of them stands in any final row, the record is settled, and it stays open where one does. (2) A record that names only a passage number whose verses have changed gets the verses: W0-F1 and R40-15 both mean the old passage 25:46-26:2.
usage: settle_items.py FINAL_ROWS ITEMS OUT (create-only; the final rows, not a batch before the last)"""
import json, re, sys
R = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8")]; norm = lambda s: " ".join(s.split()); V = [norm(v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)) for r in R for v in r.values()]
pt = lambda s: [tuple(map(int, x)) for x in re.findall(r"Matt\.(\d+)\.(\d+)", s)]; hits = lambda s: [r for r in R if pt(r["span"])[0] <= pt(s)[-1] and pt(s)[0] <= pt(r["span"])[-1]]; L = [json.loads(l) for l in open(sys.argv[2], encoding="utf-8")]; n = m = 0
def where(old):
    H = hits(old); same = len(H) == 1 and H[0]["span"] == old
    return [r["decision_id"] for r in H], "" if same else " It was written on the passage %s; those verses now stand in %s." % (old, " and ".join(r["span"] for r in H))
for x in L:
    if x["id"].startswith("R40"):
        head, body = x["order"].split("): ", 1); old = re.search(r"Matt\.\d+\.\d+-Matt\.\d+\.\d+", head)[0]; Q = [norm(p.split(": ", 1)[1]) for p in body.split(" // ")]; left = [q for q in Q if any(q in v for v in V)]; ids, w = where(old); x["decision_ids"] = ids
        if left: x["decision"] = "%d of the %d sentences quoted here still stand in the rows.%s" % (len(left), len(Q), w)
        else: n += 1; x["status"] = "settled_in_the_fix_pass"; x["decision"] = "Applied in the fix pass: %s in no row any more (compared by script with the final rows).%s" % ("the sentence quoted here stands" if len(Q) == 1 else "the %d sentences quoted here stand" % len(Q), w)
    elif x["id"] == "W0-F1":
        ids, w = where("Matt.25.46-Matt.26.2"); assert len(ids) == 2; m += 1; x["decision_ids"] = ids; x["status"] = "settled_by_the_judge_between_the_two_readers"
        x["decision"] += " Later the judge between the two readers ruled the other way: a closing sentence of this kind doesn't belong to the speech before it.%s What is left of the question, at 13:53 and 19:1, goes to the end review as CLOSE-01 and CLOSE-02." % w
open(sys.argv[3], "xb").write("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in L).encode("utf-8")); print(n, "R40 records settled,", sum(x["id"].startswith("R40") and x["status"] == "open" for x in L), "still open;", m, "named by its verses;", len(L), "items")
