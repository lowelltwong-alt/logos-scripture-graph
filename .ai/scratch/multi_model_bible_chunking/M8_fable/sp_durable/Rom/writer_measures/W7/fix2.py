p="gen_rows.py"; s=open(p,encoding="utf-8").read()
subs=[('''def rp(c, v, i, j=None): return _sl(RPT, c, v, i, j)
def sb(c, v, i, j=None): return _sl(SBT, c, v, i, j)''',
'''def rp(c, v, i, j=None): return "\x01rp:Rom.%d.%d\x02" % (c, v) + _sl(RPT, c, v, i, j)
def sb(c, v, i, j=None): return "\x01sbl:Rom.%d.%d\x02" % (c, v) + _sl(SBT, c, v, i, j)'''),
('''def _fix(s):
    return TIERFIX.sub(''','''TAGQ = re.compile("'\x01([^\x02]+)\x02([^']*)'")


def _tag(s):
    s = TAGQ.sub(lambda m: "'%s' (%s)" % (m.group(2), m.group(1)), s)
    s = re.sub(r"\(((?:rp|sbl):Rom\.\d+\.\d+)\) \(\1\)", r"(\1)", s)
    assert "\x01" not in s and "\x02" not in s, s[:200]
    return s


def _fix(s):
    s = _tag(s)
    return TIERFIX.sub('''),
("13:1-7 carries divided political-theological reception and an interpolation theory;","13:1-7 carries divided political-theological reception and an interpolation theory (INFERRED);")]
for a,b in subs:
    assert s.count(a)==1,(a[:40],s.count(a)); s=s.replace(a,b)
open(p,"w",encoding="utf-8",newline="\n").write(s); print("ok")
