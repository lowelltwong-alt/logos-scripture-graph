"""Classify how each top-level shown_beforehand sentence changed between two disputes files (paired by decision_id): the words added at the end of the sentence, and has_an_entry_here changes; print counts and ids. usage: sb_classes.py A B"""
import collections, json, sys
a, b = ({x["decision_id"]: x for x in json.load(open(p, encoding="utf-8"))["shown_beforehand"]} for p in sys.argv[1:3])
cls = collections.defaultdict(list); ent = []; other = []
for d in sorted(set(a) | set(b)):
    x, y = a.get(d), b.get(d)
    if x == y: continue
    if not x or not y: other.append(d); continue
    if x["has_an_entry_here"] != y["has_an_entry_here"]: ent.append("%s %s->%s" % (d[-3:], x["has_an_entry_here"], y["has_an_entry_here"]))
    s, t = x["sentence"].rstrip("."), y["sentence"].rstrip(".")
    if s != t: cls[t[len(s):] if t.startswith(s) else "OTHER CHANGE"].append(d[-3:])
print("differ:", sum(1 for d in set(a) | set(b) if a.get(d) != b.get(d)), "of", len(a), "/", len(b))
for k, v in sorted(cls.items(), key=lambda kv: -len(kv[1])): print("  %d sentences add %r: %s" % (len(v), k, " ".join(v)))
print("  has_an_entry_here changed:", len(ent), "; ".join(ent)); print("  only in one file:", other)
