"""seen_note.v2.py from seen_note.py: the sentence names every way the break had been shown (page edge, the list of pages, the brief naming its first verse), not only the first (readers K61: 154, 155 understated).
A place shown only by name keeps v1's words. Two places with different ways read 'at X, ...; at Y, ...'. usage: mk_seen_note_v2.py V1 OUT (create-only)"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:70]; t = t.replace(old, new)
rep('how = lambda w: "a page of their text began or ended there" if {"context", "ends"} & set(w) else "their list of pages named it" if "list" in w else "their instructions named the verse because its number differs between the editions"',
    'W3 = [({"context", "ends"}, "a page of their text began or ended there"), ({"list"}, "their list of pages named it"), ({"named", "plan"}, "their instructions named its first verse")]\n'
    'def how(w):\n    ks = [s for z, s in W3 if z & set(w)]\n    if ks == ["their instructions named its first verse"]: return "their instructions named the verse because its number differs between the editions"\n    return ks[0] if len(ks) == 1 else ", ".join(ks[:-1]) + " and " + ks[-1]')
rep('    else: s = "The breaks at %s and %s had been shown to both readers before they made their own division, by our mistake: %s at the first, and %s at the second." % (*pl, H[pl[0]].replace(" there", "").replace(" it", " it"), H[pl[1]].replace(" there", ""))',
    '    else: s = "The breaks at %s and %s had been shown to both readers before they made their own division, by our mistake: at %s, %s; at %s, %s." % (pl[0], pl[1], pl[0], H[pl[0]], pl[1], H[pl[1]])')
rep('usage: seen_note.py SEEN.json ROWS OUT.json"""', 'v2 (mk_seen_note_v2.py): every way the break had been shown is named. usage: seen_note.v2.py SEEN.json ROWS OUT.json"""')
rep('json.dump(o, open(sys.argv[3], "w", encoding="utf-8", newline="\\n")', 'json.dump(o, open(sys.argv[3], "x", encoding="utf-8", newline="\\n")')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
