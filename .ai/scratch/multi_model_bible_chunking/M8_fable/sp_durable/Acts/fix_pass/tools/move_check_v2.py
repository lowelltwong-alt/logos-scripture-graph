# v2 (any parts, each with the packet it was in before), made by port_v8.py from move_check.py sha256 a317339258f35b5906079c49099e1b3dfb2ac3bc435771dfe8e13d28ee23a92b
"""Is a new packet only a move? Every passage's block in the named parts must be byte-identical before and after; the verse text around each passage must hold the same verses. usage: NEW PART=OLD_PACKET [PART=OLD_PACKET ...]"""
import re, sys
from pathlib import Path
NEW = sys.argv[1]; OLD = dict(a.split("=", 1) for a in sys.argv[2:]); PARTS = list(OLD)
def blocks(of):
    out, head = {}, {}
    for n in PARTS:
        for k in ("reasons", "records"):
            t = Path(of(n), "Q%s_%s.md" % (n, k)).read_text(encoding="utf-8"); b = re.split(r"(?m)^(?=#+ .*M8-Acts-\d{3})", t); head[(n, k)] = b[0]
            for x in b[1:]: out[(re.search(r"M8-Acts-(\d{3})", x).group(1), k)] = (n, x.rstrip("\n"))
    return out, head
(o, ho), (n, hn) = blocks(OLD.get), blocks(lambda n: NEW); assert o.keys() == n.keys()
print("blocks", len(o), "changed text", [k for k in o if o[k][1] != n[k][1]], "moved", [(k, o[k][0], n[k][0]) for k in o if o[k][0] != n[k][0]])
L = lambda h: {l for k in [(p, "reasons") for p in PARTS] for l in h[k].split("\n") if l.strip()}  # noqa: E731
print("head lines gone", len(L(ho) - L(hn)), "new", len(L(hn) - L(ho))); print([x[:150] for x in (L(ho) - L(hn))][:4]); print([x[:150] for x in (L(hn) - L(ho))][:4])
V = lambda h, k: re.findall(r"(?m)^\W*(\d+:\d+)\b", h[k])  # noqa: E731
print({k[0]: (V(hn, k)[:1], V(hn, k)[-1:], len(V(hn, k))) for k in hn if k[1] == "reasons"})
