"""For each cut number: is it a real Strong's number in Mark's word data, where in the row, or at which nearest verse outside it, and does the row's text name that verse? usage: vz.py LISTS WORDS ROWS"""
import collections, json, re, sys
J = json.load(open(sys.argv[1], encoding="utf-8")); V = collections.defaultdict(lambda: collections.defaultdict(list)); LEM = {}
for x in open(sys.argv[2], encoding="utf-8"):
    r = json.loads(x); s = r.get("strongs") or r.get("strong") or {}; v = s.get("value") if isinstance(s, dict) else s
    for g in re.findall(r"G?0*(\d+)", str(v or "")): k = "G%04d" % int(g); V[k][r["witness"]].append(tuple(map(int, r["ref"].split(".")[1:]))); LEM.setdefault(k, (r.get("lemma") or {}).get("value"))
R = {r["decision_id"]: r for r in (json.loads(x) for x in open(sys.argv[3], encoding="utf-8") if x.strip())}; n = c = 0
for o in J["rows"]:
    e = [tuple(map(int, q.split(".")[1:])) for q in o["span"].split("-")]; a, b = e[0], e[-1]; t = json.dumps(R[o["row"]], ensure_ascii=False)
    for g in o["cut"]:
        n += 1; i = [v for v in V[g]["rp"] if a <= v <= b]; s = [v for v in V[g]["sbl"] if a <= v <= b]
        if i or s:
            if bool(i) != bool(s): print(o["row"], g, LEM[g], "in one edition only", i, s)
            continue
        c += 1; al = sorted(set(V[g]["rp"])); near = [v for v in al if v < a][-1:] + [v for v in al if v > b][:1]; print(o["row"], o["span"][5:], g, LEM.get(g), "not in the row; nearest", ["%d:%d" % v for v in near], "row's text names:", ["%d:%d" % v for v in al if re.search(r"(?<!\d)%d[:.]%d(?!\d)" % v, t)][:6])
print("entries", n, "outside the row", c)
