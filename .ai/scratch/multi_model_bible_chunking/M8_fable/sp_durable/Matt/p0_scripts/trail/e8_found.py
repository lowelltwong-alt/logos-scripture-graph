"""Which record-reader findings E8 explains: points on would_change_it / the writer's condition, and points that quote a row sentence the facts did not carry. usage: e8_found.py WORKLIST... """
import json, re, sys
W = sum((json.load(open(f, encoding="utf-8")) for f in sys.argv[1:]), [])
c = [o for o in W if o["part"] == "story" and re.search(r"would_change_it|condition|would change|revers", o["text"] + " " + o["why"], re.I)]
r = [o for o in W if o["part"] == "story" and o not in c and re.search(r"\bthe row (?:says|gives|names|itself)|row's (?:own|reason|cause)", o["why"], re.I)]
print("condition points", len(c), sorted({o["id"] for o in c})); print("row-sentence points", len(r), sorted({o["id"] for o in r})); print("story points in all", sum(o["part"] == "story" for o in W))
