"""v_k14 sixth step, P11: a judge place that ends just before this passage (or begins just after it), and whose own words name this passage's first (or last) verse, joins the entry as a fact and a position of its own
("asked about the place next to this passage"). Reader K64 found 174 missing place L, which ends at 26:2 and names 26:3 as the next opening; adj_places.py lists the other passages of this class.
usage: mk_vk14f.py V_K14E OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:70]; t = t.replace(old, new)
rep('    for p in near: q = PL[p]; P.insert(len(P) - CPOS,',
    '    PTX = lambda p: json.dumps({kk: vv for kk, vv in PL[p].items() if kk not in ("place", "division")}, ensure_ascii=False); NAMED = lambda v, p: bool(re.search(r"(?<![\\d:])%s(?!\\d)" % re.escape(v), PTX(p)))\n'
    '    adj = [(p, "ends at %s, just before this passage, and its words name %s" % (short(PL[p]["division"][-1]).split("-")[-1], a0)) for p in PL if p not in jp and p not in near and a0 != "1:1" and span_ends(PL[p]["division"][-1])[1] == k(prev(a0)) and NAMED(a0, p)] + '
    '[(p, "begins at %s, just after this passage, and its words name %s" % (nxt[d], b0)) for p in PL if p not in jp and p not in near and nxt[d] and span_ends(PL[p]["division"][0])[0] == k(nxt[d]) and NAMED(b0, p)]  # P11\n'
    '    for n, (p, how) in enumerate(adj, len(near) + 1): q = PL[p]; X0["J%d" % n] = {"who": "the judge", "when": "asked about the place next to this passage, after dividing the text for itself first", "file": ["Matt/decision_trail/judge/RULING.json"], "at": "places/%s" % p, "text": "Not asked about this passage. Its division of the place next to it %s: %s; boundary %s. %s Against it: %s What would change it: %s" % (how, " | ".join(short(z) for z in q["division"]), q["closeness"], q["why"], q["against"], q["would_change"])}\n'
    '    for p, how in adj: q = PL[p]; P.insert(len(P) - CPOS, {"who": "the judge (claude-fable-5-2), asked about the place next to this passage", "view": "its division of the place next to this passage %s: %s; boundary %s" % (how, " | ".join(short(z) for z in q["division"]), q["closeness"]), "evidence": q["why"] + " Against it: " + q["against"]})\n'
    '    for p in near: q = PL[p]; P.insert(len(P) - CPOS,')
rep('mk_vk14d.py, mk_vk14e.py): P1-P10', 'mk_vk14d.py, mk_vk14e.py, mk_vk14f.py): P1-P11')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
