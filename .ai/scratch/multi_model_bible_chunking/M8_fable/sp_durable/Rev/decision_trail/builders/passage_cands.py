"""passage_cands.py DISPUTES OUT: every place where 'the passage' / 'this passage' is the one that says, argues or concludes, with its context and whether it sits inside quotation marks or a routed item's text"""
import json, re, sys
D = json.load(open(sys.argv[1], encoding="utf-8"))
V = r"(?:(?:now|itself|still|also|as it now stands|had also|should|does not|never) )?(?:says|said|states|stated|argues|argued|explains|notes|calls|call|concludes|asks|lists|leaves|discloses|reads|carries|holds|leaned|weigh|name)\b"
pat = re.compile(r"\b(the|this) passage (?=%s)" % V, re.I)
out = []
for e in D["entries"]:
    for k in ("story", "still_open", "would_change_it", "outcome", "rival", "escalation", "before_after"):
        s = e.get(k)
        if not isinstance(s, str): continue
        for m in pat.finditer(s):
            before = s[:m.start()]
            inq = (before.count('"') % 2 == 1) or (before.count("“") > before.count("”")) or (len(re.findall(r"(?<![\w])'", before)) % 2 == 1)
            seg_end = s.find("(sent on in", m.end()); seg_start = s.rfind(")", 0, m.start())
            in_item = k == "still_open" and seg_end >= 0 and "(settled since" not in s[max(seg_start, 0):m.start()] and "(reworded since" not in s[max(seg_start, 0):m.start()]
            out.append({"n": len(out) + 1, "decision_id": e["decision_id"], "field": k, "at": m.start(), "phrase": s[m.start():m.end() + 25], "context": s[max(0, m.start() - 110):m.end() + 70], "in_quote": inq, "in_routed_item_text": in_item})
json.dump(out, open(sys.argv[2], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
for o in out: print(o["n"], o["decision_id"], o["field"], "Q" if o["in_quote"] else "-", "I" if o["in_routed_item_text"] else "-", "|", o["context"].replace("\n", " ")[:230])
