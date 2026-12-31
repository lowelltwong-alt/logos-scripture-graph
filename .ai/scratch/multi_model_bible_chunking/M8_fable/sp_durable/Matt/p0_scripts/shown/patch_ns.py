"""Nothing a confirm reader sees before its own division may give a break away: the ends of a passage never fall on an edge of our rows, as they are or as they were; the parts can be given by hand, so that no part's rows give away the edges of a later one; the brief names no number of rows or changes. usage: patch_ns.py OLD_MK NEW_MK OLD_TEMPLATE NEW_TEMPLATE"""
import sys
from pathlib import Path
def go(src, dst, E):
    t = Path(src).read_text(encoding="utf-8")
    for a, b in E:
        if t.count(a) != 1: raise SystemExit("REFUSED: %d of %r" % (t.count(a), a[:80]))
        t = t.replace(a, b)
    open(dst, "xb").write(t.encode("utf-8"))
go(sys.argv[1], sys.argv[2], [
 ('ap.add_argument("--hold", default=""', 'ap.add_argument("--groups", default="", help="the parts by hand: row ids with a comma between them and a slash between the parts, in book order; for a packet whose rows stand close together, so that the rows of one part do not show the edges of the next"); ap.add_argument("--small-letters", action="store_true", help="the capitals of a Greek edition can follow its own paragraphs, and the WEB repeats its opening quotation mark at each new paragraph of a running speech: both Greek texts in small letters, and the repeated marks left out"); ap.add_argument("--hold", default=""'),
 ('show |= set(range(max(0, s - wide(web[s], 2, 4)), min(len(web), e + 1 + wide(web[e], 3, 4))))', '''lo, hi = max(0, s - wide(web[s], 2, 4)), min(len(web), e + 1 + wide(web[e], 3, 4))
        while 0 < lo and lo in EDGE: lo -= 1
        while hi < len(web) and hi in EDGE: hi += 1
        show |= set(range(lo, hi))'''),
 ('def text(ids, head):\n', 'EDGE = {ix[sp2(r)[0]] for r in list(A.values()) + list(B.values())}  # where a row begins now or began before; a passage may not begin or end there\nsmall = lambda s, k: "".join(c.lower() if c.isupper() or c.istitle() else c for c in s) if a.small_letters and k != "web" else s  # letter by letter, so that nothing else can change\nonce, op = {}, False  # the WEB without an opening quotation mark while the speech is already open\nfor v in web:\n    o = []\n    for c in " ".join(W["web"][v].split()):\n        if not (c == "“" and op): o.append(c)\n        op = True if c == "“" else False if c == "”" else op\n    once[v] = "".join(o)\n\n\ndef text(ids, head):\n'),
 ('Where a passage begins or ends says nothing about a division.", ""]', 'A passage may begin or end in the middle of a unit.%s" % (" Both Greek texts are set in small letters throughout, and the WEB has an opening quotation mark only where a speech opens; neither says anything about the units." if a.small_letters else ""), ""]'),
 ('t.append("%s: %s" % (n, " ".join(W[k][web[i]].split()) if web[i] in W[k] else "(this edition does not print the verse)"))', 't.append("%s: %s" % (n, small(once.get(web[i]) if k == "web" and a.small_letters else " ".join(W[k][web[i]].split()), k) if web[i] in W[k] else "(this edition does not print the verse)"))'),
 ('out = Path(a.out); out.mkdir(', '''if a.groups:
    G = [x.split(",") for x in a.groups.split("/")]
    if [k for g in G for k in g] != order: sys.exit("REFUSED: --groups does not name the rows of the packet once and in book order: %s" % order)
    if any(len({n for n, g in enumerate(G) for k in g if k in stand(i)}) > 1 for i in lst["items"]): sys.exit("REFUSED: --groups parts the rows of one asked change")
out = Path(a.out); out.mkdir('''),
])
go(sys.argv[3], sys.argv[4], [
 ('For {{N_JUDGE}} rows, the changed ones, their neighbours and any where a change was refused:', 'For the changed rows, their neighbours and any where a change was refused:'),
 ('For {{N_ITEMS}} asked changes:', 'For the changes that were asked for:'),
 ('Nothing in it shows how we divide the book.', 'Nothing in it shows how we divide the book; a passage may begin or end in the middle of a unit.'),
])
