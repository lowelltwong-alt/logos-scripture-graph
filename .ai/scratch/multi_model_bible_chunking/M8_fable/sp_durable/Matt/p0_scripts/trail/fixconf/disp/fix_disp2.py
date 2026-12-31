"""gen_dispositions.v2.py from the first draft: an OPEN entry finding is settled by the FC E items on its decision (all true, or each other verdict followed up), as mk_confirm_packets.v4 built
E items from the open tests; every version of its open test (open_tests_all.json holds later versions under the same n) is recorded beside it, for information only. usage: fix_disp2.py IN OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:60]; t = t.replace(old, new)
rep(''' entry marks -> dispose_final1's disposition of each finding (an OPEN one by its text test in open_tests_all.json, run here on the installed entries), and the FC E items on that decision;''',
    ''' entry marks -> dispose_final1's disposition of each finding, and the FC E items on that decision; an OPEN finding is settled by those FC E items (mk_confirm_packets.v4 built E items from its open
   tests), and every version of its text test in open_tests_all.json, run here on the installed entries, is recorded beside it for information only;''')
rep('''OPEN = [x for x in DS if x["disposition"] == "OPEN"]; T = {str(t[0]): t for t in OT}
def otest(k):
    n, d, f, rx, why = T[str(k)]; t = " ".join(json.dumps(E[d].get(z), ensure_ascii=False) for z in f.split("|")); return bool(re.search(rx, t, re.S)), why''', '''OPEN = [x for x in DS if x["disposition"] == "OPEN"]
def otests(k):
    r = []
    for n, d, f, rx, why in OT:
        if re.fullmatch(r"%d[a-z]?" % k, str(n)): t = " ".join(json.dumps(E[d].get(z), ensure_ascii=False) for z in f.split("|")); r.append({"n": n, "fields": f, "pass_now": bool(re.search(rx, t, re.S)), "meaning": why})
    return r''')
rep('''        wl = [w for w in WL if w["lane"] == L and w["kind"] == k and (w.get("decision") or None) == d]''', '''        wl = [w for w in WL if w["lane"] == L and w["kind"] == k and (w.get("decision") or None) == d]
        if d: rec["fc"] = fc(d, "S" if k == "story" else "E")
        fcE = rec["fc"] and not any(z["unhandled"] for z in rec["fc"])''')
rep('''                if ds and ds[0]["disposition"] == "OPEN": ok, why = otest(OPEN.index(ds[0])); f["open_test"] = {"n": OPEN.index(ds[0]), "pass": ok, "meaning": why}; f["settled"] = ok''', '''                if ds and ds[0]["disposition"] == "OPEN": f["open_tests"] = otests(OPEN.index(ds[0])); f["settled_by"] = "FC E items on this decision: " + ", ".join("%s %s" % (z["item"], z["verdict"]) for z in rec["fc"]); f["settled"] = bool(fcE)''')
rep('''        if d: rec["fc"] = fc(d, "S" if k == "story" else "E")
    fs = rec["findings"]''', '''    fs = rec["findings"]''')
rep('''"| findings", [(z.get("state"), z.get("disposition"), z.get("open_test", {}).get("pass")) for z in r["findings"]][:3]''', '''"| findings", [(z.get("state"), z.get("disposition")) for z in r["findings"]][:3]''')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
