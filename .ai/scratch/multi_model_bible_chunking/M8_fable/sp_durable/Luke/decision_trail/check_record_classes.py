"""The classes the record readers found, over every entry; exit 1 on any. usage, from SP: sweep.py DISPUTES.json"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); E = json.load(open(sys.argv[1], encoding="utf-8"))["entries"]; R = {json.loads(l)["decision_id"]: json.loads(l)["confidence"] for l in open("Luke/close/rows_final.v6.jsonl", encoding="utf-8") if l.strip()}; bad = []
for e in E:
    k = e["decision_id"][-3:]; sent = not e["escalation"].startswith("Not escalated"); so = e["still_open"]; P = r"end review|sent on|end of the campaign"
    if sent and not re.search(P, e["story"]): bad.append((k, "the story does not say that a question was sent on"))
    if sent and not re.search(P + "|with the end review", so) : bad.append((k, "still open does not say that a question was sent on: " + so[:90]))
    if sent and re.search(r"No question was sent on", so) and k != "064": bad.append((k, "still open says that no question was sent on"))
    if not sent and re.search(P, e["story"]) and not re.search(r"[Nn]o question", e["story"]): bad.append((k, "the story says sent on, the escalation does not: " + re.search(r"[^.]*(?:%s)[^.]*" % P, e["story"])[0][:120]))
    if so.strip() in ("Nothing.", "Nothing"): bad.append((k, "still open: Nothing"))
    for f in ("story", "still_open", "would_change_it", "outcome"):
        for s in re.split(r"(?<=[.;])\s+", e[f]):
            if re.search(r"confidence|grade", s):
                for m in re.finditer(r"\b(medium[- _]low|medium|low|high)\b", s):
                    if m[1].replace("-", "_").replace(" ", "_") != R[e["decision_id"]]: bad.append((k, "grade %s, row %s: %s" % (m[1], R[e["decision_id"]], s[:100])))
print("sweep: %d entries, %d faults" % (len(E), len(bad))); [print(" ", *b) for b in bad]; sys.exit(bool(bad))
