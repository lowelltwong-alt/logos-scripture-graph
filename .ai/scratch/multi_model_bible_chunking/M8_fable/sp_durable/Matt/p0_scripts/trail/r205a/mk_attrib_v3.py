"""attrib.v3.py from attrib.v2.py, following the generator's own rules (gen_disputes.v_k14.py line 104: a question joins an entry when a verse it cites lies in the entry's span or
on its edges; merged rows leave id gaps, so 'the row before it' is the decision whose final span touches, not id +-1):
 - NEIGHBOR = some decision of a place has a final span adjacent to the quoting decision's final span;
 - VERSE_TIE = the place's own string cites (c:v or Matt.c.v) a verse inside the quoting decision's final span or one verse either side.
usage: mk_attrib_v3.py V2.py OUT.py (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(a, b):
    global t; assert t.count(a) == 1, a[:60]; t = t.replace(a, b)
rep('''        if len(v) >= 40: S.append((f, at, frozenset(ctx | {int(m) for m in ID.findall(at)}), v))''',
    '''        if len(v) >= 40: S.append((f, at, frozenset(ctx | {int(m) for m in ID.findall(at)}), v, frozenset(w for w in (vo("%s:%s" % x) for x in re.findall(r"(?<![\\d:.])(\\d{1,2})[:.](\\d{1,3})(?![\\d])", v)) if w is not None)))''')
rep('''        txt = val[x[1]:x[1] + x[2]]; pl = [(f, at, c) for f, at, c, s in S if txt in s]''',
    '''        txt = val[x[1]:x[1] + x[2]]; pl5 = [(f, at, c, vs) for f, at, c, s, vs in S if txt in s]; pl = [(f, at, c) for f, at, c, vs in pl5]
        adj = (lambda a, b: {w for w, (p, q) in SPAN.items() if q == a - 1 or p == b + 1})(*SPAN[u]) if u in SPAN else set()''')
rep('''        elif any({u - 1, u + 1} & c for f, at, c in pl): cl = "NEIGHBOR"''', '''        elif any(adj & c for f, at, c in pl): cl = "NEIGHBOR"
        elif u in SPAN and any(SPAN[u][0] - 1 <= w <= SPAN[u][1] + 1 for f, at, c, vs in pl5 for w in vs): cl = "VERSE_TIE"''')
rep('"schema": "m8_r205a_attribution.v2", "made_by": "attrib.v2.py"', '"schema": "m8_r205a_attribution.v3", "made_by": "attrib.v3.py"')
t = '"""v3 (mk_attrib_v3.py): NEIGHBOR by span adjacency; VERSE_TIE by cited verses (the generator\'s line-104 rule). ' + t[3:]
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
