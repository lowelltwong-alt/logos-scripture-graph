import importlib.util, json, sys
s = importlib.util.spec_from_file_location("cmt", sys.argv[1]); C = importlib.util.module_from_spec(s); s.loader.exec_module(C)
D = json.load(open(sys.argv[2], encoding="utf-8")); E = {}
def walk(o):
    if isinstance(o, dict):
        if isinstance(o.get("decision_id"), str) and "story" in o: E[o["decision_id"]] = o
        else: [walk(v) for v in o.values()]
    elif isinstance(o, list): [walk(v) for v in o]
walk(D); print(len(E))
for n in ("034", "070", "164", "099", "108", "113", "073"):
    e = E["M8-Matt-" + n]; print(n, {k: type(e.get(k)).__name__ + (":" + str(len(e[k])) if isinstance(e.get(k), (str, list)) else "") for k in ("story", "still_open", "would_change_it", "outcome", "escalation", "before_after")}, sorted(e["ruling"]))
e = E["M8-Matt-070"]; n = ("M8-Matt-070",); w = e["story"].split(" ")[0:6]; old = " ".join(w)
base = {"id": "K71-F1", "decision_id": "M8-Matt-070", "kind": "false", "where": "story", "fixes": [{"old": old, "new": "NEW " + old}]}
for tag, ch in (("good", {}), ("twice", {"fixes": [{"old": "the", "new": "a"}]}), ("absent", {"fixes": [{"old": "zzqq", "new": "a"}]}), ("nofix", {"fixes": []}), ("frozen", {"where": "ruling/reason"}), ("list", {"where": "positions/1/view"}), ("still_open", {"where": "still_open", "fixes": [{"old": str(e["still_open"])[:20], "new": "x y z"}]}), ("escalation", {"where": "escalation", "fixes": [{"old": str(e["escalation"])[:20], "new": "x y z"}]})):
    r = C.own_words(e, [dict(base, **ch)], n); print(tag, r[1], r[2])
