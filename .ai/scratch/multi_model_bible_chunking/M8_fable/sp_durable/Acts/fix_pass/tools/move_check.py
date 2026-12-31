"""Is packet_v6 only a move? Every passage's block in parts 27 and 35 must be byte-identical before and after; the verse text around each passage must hold the same verses. usage: OLD NEW"""
import re, sys
from pathlib import Path
def blocks(d):
    out, head = {}, {}
    for n in ("27", "35"):
        for k in ("reasons", "records"):
            t = Path(d, "Q%s_%s.md" % (n, k)).read_text(encoding="utf-8"); b = re.split(r"(?m)^(?=#+ .*M8-Acts-\d{3})", t); head[(n, k)] = b[0]
            for x in b[1:]: out[(re.search(r"M8-Acts-(\d{3})", x).group(1), k)] = (n, x.rstrip("\n"))
    return out, head
(o, ho), (n, hn) = blocks(sys.argv[1]), blocks(sys.argv[2]); assert o.keys() == n.keys()
print("blocks", len(o), "changed text", [k for k in o if o[k][1] != n[k][1]], "moved", [(k, o[k][0], n[k][0]) for k in o if o[k][0] != n[k][0]])
L = lambda h: {l for k in (("27", "reasons"), ("35", "reasons")) for l in h[k].split("\n") if l.strip()}  # noqa: E731
print("head lines gone", len(L(ho) - L(hn)), "new", len(L(hn) - L(ho))); print([x[:150] for x in (L(ho) - L(hn))][:4]); print([x[:150] for x in (L(hn) - L(ho))][:4])
V = lambda h, k: re.findall(r"(?m)^\W*(\d+:\d+)\b", h[k])  # noqa: E731
print({k[0]: (V(hn, k)[:1], V(hn, k)[-1:], len(V(hn, k))) for k in hn if k[1] == "reasons"})
