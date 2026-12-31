"""End-review items for the breaks that were drawn first only by readers who had been shown them. usage: shown_items.py SEEN.json FINAL_ROWS OUT.jsonl"""
import json, re, sys
d = json.load(open(sys.argv[1], encoding="utf-8")); R = [json.loads(l) for l in open(sys.argv[2], encoding="utf-8")]; sp = lambda r: ["%s:%s" % x for x in re.findall(r"\.(\d+)\.(\d+)", r["span"])]
W = {"context": "by verses marked as context at the end of a page", "ends": "by a page that began or ended there", "list": "by the list of pages in the brief", "opened": "by rows of ours that it had opened before", "named": "by the brief, which names the verse", "plan": "by the plan's section on the witnesses, which names the verse"}
def way(ws): ws = [W[w] for w in ("context", "ends", "list", "opened", "named", "plan") if w in ws and not (w == "named" and "list" in ws)]; return ", and ".join([", ".join(ws[:-1]), ws[-1]] if len(ws) > 2 else ws)
L = d["drawn_first_only_by_readers_who_had_been_shown_it"]
with open(sys.argv[3], "xb") as f:
    for i, o in enumerate(L, 1):
        a, b = o["break"].split("/"); ids = [r["decision_id"] for r in R if sp(r)[-1] == a or sp(r)[0] == b]; assert len(ids) == 2, (o["break"], ids)
        t = "Should there be a break at %s? Our rows have it. It was drawn first only by readers who had been shown it, by our mistake, so their marks do not count as independent." % o["break"]
        G = {}; [G.setdefault(way(w), []).append(n) for n, w in o["drawn_first_by"].items()]
        for w, n in G.items(): t += " The %s had been shown it %s." % (" and the ".join(n), w)
        if o["marked_unsure_by"]: t += " Marked as unsure by the %s, which drew it." % " and the ".join(o["marked_unsure_by"])
        for n, v in o["had_it_in_the_text_and_did_not_draw_it"].items(): t += " The %s had it in its text and did not draw it%s." % (n, ", but marked it as unsure" if v["marked_unsure"] else "")
        f.write((json.dumps({"schema": "m8_fable_end_review_item.v1", "book": "Matt", "id": "SHOWN-%02d" % i, "from": "the orchestrating session, from the count of breaks shown beforehand", "ruling": "route_to_fable", "decision": "The rows stand as they are; this question goes to the end review.", "order": t, "source": "Matt/decision_trail/readers/shown_before.v1.json", "status": "open", "decision_ids": ids}, ensure_ascii=False) + "\n").encode("utf-8")); print(t)
