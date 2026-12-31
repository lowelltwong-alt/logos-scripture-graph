"""mk_confirm_packets.py second version, by exact replacements on the first. usage: fix_mkcp.py IN OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, (old[:70], t.count(old)); t = t.replace(old, new)
rep('def w_writer(d, now): r = R7[d]; return ["row %s %s: %s" % (r["decision_id"], k, r[k] if isinstance(r[k], str) else json.dumps(r[k], ensure_ascii=False)) for k in ("strongest_rejected_alternative", "boundary_rationale", "device_notes") if r.get(k)] + fixitems(now)',
    'def w_writer(d, now):\n    r = R7[d]; js = lambda s: json.dumps(s, ensure_ascii=False)[1:-1]\n    return ["By script: row %s field %s (%d characters) stands whole and byte for byte in NOW: %s" % (r["decision_id"], k, len(r[k]), "yes" if (r[k] in now or js(r[k]) in now) else "NO") for k in ("strongest_rejected_alternative", "boundary_rationale", "device_notes") if isinstance(r.get(k), str) and r.get(k)] + fixitems(now)')
rep('def w_ba(d, now): return fixitems(now)', 'def w_ba(d, now): return fixitems(" ".join("item %d" % i["n"] for i in json.loads(now).get("fix_list_items", [])))')
rep('        w = ["the passage\'s story, still_open as it now stands: " + st["still_open"], "the passage\'s entry, the writer\'s position: " + cut(now_of(d, "writer"), 1500)]', '        w = ["the passage\'s story, still_open as it now stands: " + st["still_open"]]')
rep('''w = ["Matt_web_clean.txt, by script: %d chapter headings; the line after each heading that is not empty: %s" % (len([l for l in (B / "Matt_web_clean.txt").read_text(encoding="utf-8").split("\\n") if l.startswith("===== MATTHEW")]), "pilcrow (¶) in every case" if all(True for _ in [0]) else "")]''',
    '''WL = (B / "Matt_web_clean.txt").read_text(encoding="utf-8").split("\\n"); hd = [i for i, l in enumerate(WL) if l.startswith("===== MATTHEW")]; nx = [next(l for l in WL[i + 1:] if l.strip()) for i in hd]; w = ["Matt_web_clean.txt, by script: %d chapter headings; the first line after a heading that is not empty is a pilcrow (¶) after %d of them" % (len(hd), sum(l == "\\u00b6" for l in nx))] + ["Matt_web_clean.txt lines %d-%d: %s" % (i + 1, i + 3, " / ".join(WL[i:i + 3])) for i in hd[:2]]''')
rep('''for i, k in enumerate(K):
    add("S", k["decision"], "story %s, sentence %d of corrections.v13" % (k["field"], i + 1), k["new"], ["fact %s: %s" % (s, cut(str(F[k["decision"]].get(s, {}).get("text", "(no such fact)")), 2500)) for s in dict.fromkeys(flat(k["sources"]))])''',
    '''shownf = set()
def facts_once(d, keys):
    out = []
    for s in dict.fromkeys(keys):
        if (d, s) in shownf: out.append("fact %s: (shown above for this passage)" % s)
        else: shownf.add((d, s)); out.append("fact %s: %s" % (s, cut(str(F[d].get(s, {}).get("text", "(no such fact)")), 2500)))
    return out
for i, k in sorted(enumerate(K), key=lambda ik: ik[1]["decision"]):
    add("S", k["decision"], "story %s, sentence %d of corrections.v13" % (k["field"], i + 1), k["new"], facts_once(k["decision"], flat(k["sources"])))''')
rep('''        add("S", d, "story %s (new story)" % f, s[f], ["fact %s: %s" % (k, cut(str(F[d].get(k, {}).get("text", "(no such fact)")), 2500)) for k in dict.fromkeys(flat(s["sources"][f]))])''',
    '''        add("S", d, "story %s (new story)" % f, s[f], facts_once(d, flat(s["sources"][f])))''')
rep('order = {"R": 0, "A": 1, "S": 2, "E": 3}; items.sort(key=lambda x: (order[x["kind"]], x["decision"]))', 'order = {"R": 0, "A": 1, "S": 2, "E": 3}; items.sort(key=lambda x: order[x["kind"]])  # stable: S keeps passage order, so a fact shown once comes before its later mentions')
rep('items, seen = [], set()', 'items, seen = [], set()\nDI = sorted(DI, key=lambda x: x["decision"]); OT = sorted(OT, key=lambda t: t[1])')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
