"""Every sentence in the rows that names a church, a tradition, a school, a teacher or a reader group, with NO sentence skipped, not even
the credit lines. Prints each sentence once with its rows, and says which are already on the fix list."""
import collections, json, re, sys
R = [json.loads(x) for x in open(sys.argv[1], encoding="utf-8") if x.strip()]; F = json.load(open(sys.argv[2], encoding="utf-8"))["items"]; on = collections.defaultdict(list)
for i in F:
    for d in i["rows"]: on[d].append(i["wrong"])
P = r"(?i)\b(catholic|protestant|orthodox|roman|reformed|reformation|reformers|lutheran|luther|calvin\w*|zwingli\w*|baptist|anglican|evangelical|pentecostal|methodist|presbyterian|anabaptist|mormon|jehovah|adventist|churches|church|tradition\w*|confession\w*|creed\w*|denominat\w*|patristic|fathers?|augustin\w*|jerome|aquinas|chrysostom|scholars?|scholarship|commentators?|interpreters?|exeget\w*|theolog\w*|dogma\w*|doctrin\w*|magisteri\w*|pope|papal|eastern|western|latin|vulgate|council|trent|preterist\w*|futurist\w*|dispensation\w*|millenni\w*|sacrament\w*|eucharist\w*|transubstantiat\w*|perpetual virgin\w*|teachers?|school)\b"
def lv(v, p):
    if isinstance(v, str): yield p, v
    elif isinstance(v, list):
        for i, x in enumerate(v): yield from lv(x, "%s[%d]" % (p, i))
    elif isinstance(v, dict):
        for k, x in v.items(): yield from lv(x, p + "." + k)
n = 0; out = collections.OrderedDict(); w = collections.Counter()
for r in R:
    for k, v in r.items():
        for p, s in lv(v, k):
            for q in re.split(r"(?<=[.;])\s+(?=[A-ZΑ-ΩἈ-Ὧ\"0-9⸀⸂])", s):
                n += 1; m = re.findall(P, q)
                if m: out.setdefault(q, []).append((r["decision_id"], p, any(q[:60] in x for x in on[r["decision_id"]]))); w.update(x.lower() for x in m)
print(n, "sentences read;", len(out), "with a name or group word;", dict(w))
for q, L in out.items():
    if not all(x[2] for x in L): print("NOT ON LIST", [x[0] for x in L][:4], L[0][1], "|", q[:int(sys.argv[3])])
