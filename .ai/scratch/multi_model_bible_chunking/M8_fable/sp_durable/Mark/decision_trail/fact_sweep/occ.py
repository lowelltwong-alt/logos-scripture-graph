import collections, json, re, sys
from pathlib import Path
O = json.loads(Path(sys.argv[2]).read_text(encoding="utf-8")); occ = {"rp": collections.defaultdict(collections.Counter), "sbl": collections.defaultdict(collections.Counter)}; keys = set()
for x in open(sys.argv[1] + "/lexical/mark_words.v1.jsonl", encoding="utf-8"):
    r = json.loads(x); keys |= set(r)
    s = r.get("strongs") or r.get("strong") or {}; v = s.get("value") if isinstance(s, dict) else s
    for g in re.findall(r"G?0*(\d+)", str(v or "")): occ[r["witness"]]["G%04d" % int(g)][r["ref"][5:].replace(".", ":")] += 1
if not occ["rp"]: sys.exit("no numbers; keys %s" % sorted(keys))
f = lambda c: " ".join(v + ("x%d" % n if n > 1 else "") for v, n in sorted(c.items(), key=lambda q: tuple(map(int, q[0].split(":")))))  # noqa: E731
for d, k, s, G in O:
    if not G: continue
    cited = set(re.findall(r"\b\d+:\d+", s)); G = ["G%04d" % int(g[1:]) for g in G]; union = set().union(*(set(occ["rp"][g]) | set(occ["sbl"][g]) for g in G)); stray = sorted(cited - union)
    print("##", d, k[:8], "| cited verses holding none of these numbers:", stray or "-"); print("  ", s[:420])
    for g in G: a, b = occ["rp"][g], occ["sbl"][g]; print("   %s RP %d [%s]%s" % (g, sum(a.values()), f(a) if len(a) <= 14 else "%d verses; uncited: many" % len(a), "" if a == b else " SBL %d [%s]" % (sum(b.values()), f(b) if len(b) <= 14 else "%d verses" % len(b))))
