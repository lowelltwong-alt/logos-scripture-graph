import sys; sys.path.insert(0, sys.argv[1]); from story_facts import *
N = json.load(open(sys.argv[1] + "/open_edits.json", encoding="utf-8")); D2 = {i: dict(e, still_open=N.get(i, e["still_open"])) for i, e in D.items()}; assert set(N) <= set(D)
bad = [i for i, e in N.items() if re.search(r"M8-|\bR[SF]\b|\bG\d{4}|\bP\d\d?\b|[Ͱ-Ͽἀ-῿“”\"]", e)]; print(len(N), "edits; form faults", bad, "; still 'nothing':", [i for i in D2 if re.match(r"(?i)nothing", D2[i]["still_open"])])
EN = {x["decision_id"][-3:]: x for x in json.load(open("Luke/decision_trail/trial/disputes.trial6.json", encoding="utf-8"))["entries"]}
for i, e in D2.items():
    sent = not EN[i]["escalation"].startswith("Not escalated"); says = bool(re.search(r"sent on|end review", e["still_open"])) and not re.search(r"[Nn]o question was sent on", e["still_open"])
    if sent != says: print("sent on?", i, sent, says, "|", e["still_open"][:160])
print("--- causes and joint claims in stories")
for i, e in D.items():
    for s in re.split(r"(?<=[.?!])\s+", e["story"]):
        if re.search(r"confiden|graded?\b|rating|weak edge|weaker edge", s): print(i, "C", s[:260])
