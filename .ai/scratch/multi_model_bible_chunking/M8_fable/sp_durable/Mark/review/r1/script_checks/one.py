import collections, json, re, sys
sys.argv = [sys.argv[0], "Mark/review/r1/reviewed_rows.jsonl", sys.argv[1]]
src = open("%s" % sys.argv[2].replace("out.json", "editions.py"), encoding="utf-8").read().split("CUE = ")[0]; exec(src)
E = json.load(open(sys.argv[2], encoding="utf-8")); n = collections.Counter()
LACK = r"(?i)lacks|without|does not (print|have|carry)|no counterpart|adds|missing|only in|RP-only|omits|not in SBLGNT|leaves out|absent|not print"
for e in E:
    if e["class"] not in ("one edition quoted",): continue
    q = e["sentence"]; Q = re.findall(r"((?:" + GK + "|" + SG + r")[^A-Za-z()\"]*?)[\"”]?\s*\((rp|sbl):Mark\.(\d+\.\d+)", q)
    lack = bool(re.search(LACK, q)); n["lack" if lack else "other"] += 1
    for w, k, v in Q:
        o = "sbl" if k == "rp" else "rp"; inn = " %s " % sk(w) in T[o].get(cv(v), "")
        if lack and inn: print("LACK?", e["row"], k, v, w.strip()[:40], "|", q[:230])
        if not lack and re.search(r"(?i)both|alike|same", q) and not inn: print("SHARE?", e["row"], k, v, w.strip()[:40], "|", q[:200])
print(dict(n))
