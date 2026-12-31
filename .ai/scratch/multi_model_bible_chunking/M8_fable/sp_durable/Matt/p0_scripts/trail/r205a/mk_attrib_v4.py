"""attrib.v4.py from attrib.v3.py. v3 left 26 copies OTHER, of three kinds: (1) bracket labels such as 'the second confirm reader, who judged the edge ' that the generator
assembles from an ordinal and a literal (no single literal holds them); (2) routed-item fields ('from') whose item ties to the entry by a verse or passage number cited in a
sibling field, which the generator's line-104 rule reads; (3) a 40-character piece whose leading space came from the template ('Its notes: '), so the field it was copied
from (without the space) was not searched. v4: TEMPLATE_TEXT also when the text is covered left to right by pieces (3+ chars) of the literals or ordinals; an object's
decisions also come from 'passage/row/entry/decision nnn' mentions in any of its string fields, and VERSE_TIE reads the verses cited by every string field of every object above
the place; places are searched for the text and for the text stripped of edge spaces.  usage: mk_attrib_v4.py V3.py OUT.py (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(a, b):
    global t; assert t.count(a) == 1, a[:60]; t = t.replace(a, b)
rep('''    if "from" in d and "to" in d''', '''    for x in d.values():
        if isinstance(x, str):
            for g in re.findall(r"\\b(?:passage|row|entry|decision)s? ((?:\\d{3}(?:\\s*(?:/|,|and|&)\\s*)?)+)", x): s |= {int(n) for n in re.findall(r"\\d{3}", g)}
    if "from" in d and "to" in d''')
rep('''def walk(v, at, f, ctx, story):''', '''VR = lambda v: {w for w in (vo("%s:%s" % x) for x in re.findall(r"(?<![\\d:.])(\\d{1,2})[:.](\\d{1,3})(?![\\d])", v)) if w is not None}
def walk(v, at, f, ctx, story, ovs=frozenset()):''')
rep('''        if len(v) >= 40: S.append((f, at, frozenset(ctx | {int(m) for m in ID.findall(at)}), v, frozenset(w for w in (vo("%s:%s" % x) for x in re.findall(r"(?<![\\d:.])(\\d{1,2})[:.](\\d{1,3})(?![\\d])", v)) if w is not None)))''',
    '''        if len(v) >= 40: S.append((f, at, frozenset(ctx | {int(m) for m in ID.findall(at)}), v, frozenset(ovs | VR(v))))''')
rep('''        c2 = ctx | own(v)
        for k, x in v.items(): walk(x, f"{at}/{k}", f, c2 | ({int(k)} if story and re.fullmatch(r"\\d{3}", k) else set()), story)
    elif isinstance(v, list): [walk(x, f"{at}/{i}", f, ctx, story) for i, x in enumerate(v)]''', '''        c2 = ctx | own(v); o2 = ovs | {w for x in v.values() if isinstance(x, str) for w in VR(x)}
        for k, x in v.items(): walk(x, f"{at}/{k}", f, c2 | ({int(k)} if story and re.fullmatch(r"\\d{3}", k) else set()), story, frozenset(o2))
    elif isinstance(v, list): [walk(x, f"{at}/{i}", f, ctx, story, ovs) for i, x in enumerate(v)]''')
rep('''pl5 = [(f, at, c, vs) for f, at, c, s, vs in S if txt in s]''', '''pl5 = [(f, at, c, vs) for f, at, c, s, vs in S if txt in s or (txt.strip() != txt and len(txt.strip()) >= 30 and txt.strip() in s)]''')
rep('''        elif any(txt in s for s in LIT): cl = "TEMPLATE_TEXT"''', '''        elif any(txt in s for s in LIT) or lit_cover(txt): cl = "TEMPLATE_TEXT"''')
rep('''fz = {v["path"]''', '''LJ = "\\x00" + "\\x00".join(LIT + ["first", "second", "third", "fourth", "the first", "the second", "the third"]) + "\\x00"
def lit_cover(x):
    i = 0
    while i < len(x):
        n = 0
        for L in range(len(x) - i, 2, -1):
            if x[i:i + L] in LJ: n = L; break
        if not n:
            if x[i] in " ,.;:()[]'\\"-": n = 1
            else: return False
        i += n
    return True
fz = {v["path"]''')
rep('"schema": "m8_r205a_attribution.v3", "made_by": "attrib.v3.py"', '"schema": "m8_r205a_attribution.v4", "made_by": "attrib.v4.py"')
t = '"""v4 (mk_attrib_v4.py): assembled template labels, sibling-field ties, edge-space strip. ' + t[3:]
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
