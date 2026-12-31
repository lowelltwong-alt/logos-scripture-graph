"""old_new.py OLD.json NEW.json EDITS.json OUT.md: every field of every entry that differs, sentence by sentence, with the finding that asked for it; what no edit accounts for is marked"""
import collections, difflib, json, re, sys
O, N = ({e["decision_id"][-3:]: e for e in json.load(open(p, encoding="utf-8"))["entries"]} for p in sys.argv[1:3]); ED = json.load(open(sys.argv[3], encoding="utf-8")); ED = ED if isinstance(ED, list) else ED["edits"]
why = collections.defaultdict(list)
for x in ED: why[(x["id"][-3:], x["field"])].append(next((x[q] for q in ("because",) if x.get(q)), ""))
def flat(v, p=""):
    if isinstance(v, dict): return {k2: t for k, w in v.items() for k2, t in flat(w, p + "." + k if p else k).items()}
    if isinstance(v, list): return {k2: t for i, w in enumerate(v) for k2, t in flat(w, "%s[%d]" % (p, i)).items()}
    return {p: str(v)}
S = lambda t: [x for x in re.split(r"(?<=[.?!])\s+", t) if x]
out, n, un = [], collections.Counter(), []
for k in sorted(N):
    if k not in O: out.append("\n## %s (new entry, whole)\n" % k + "\n".join("- **%s**: %s" % (f, x) for f, x in flat({q: w for q, w in N[k].items() if q not in ("story_by", "story_date", "decision_id")}).items())); continue
    a, b = flat(O[k]), flat(N[k]); rows = []
    for f in sorted(set(a) | set(b)):
        if a.get(f) == b.get(f): continue
        x, y = S(a.get(f, "")), S(b.get(f, "")); m = difflib.SequenceMatcher(None, x, y, autojunk=False); old, new = [], []
        for t, i, j, i2, j2 in m.get_opcodes():
            if t != "equal": old += x[i:j]; new += y[i2:j2]
        src = [w for (d, g), ws in why.items() if d == k and (f.endswith(g) or g in f) for w in ws]; n[f.split("[")[0]] += 1
        if not src: un.append((k, f))
        rows.append("- **%s**%s\n  - old: %s\n  - new: %s" % (f, " (%s)" % "; ".join(src) if src else "", " ".join(old) or "(nothing)", " ".join(new) or "(nothing)"))
    if rows: out.append("\n## %s\n%s" % (k, "\n".join(rows)))
open(sys.argv[4], "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n"); print(dict(n)); print(len(un), "fields no edit names:", collections.Counter(f.split("[")[0] for _, f in un)); print(un[:60])
