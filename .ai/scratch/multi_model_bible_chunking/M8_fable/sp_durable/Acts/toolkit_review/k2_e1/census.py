"""Independent write-site census over the pinned Python files (read-only).
A: the generator's WRITE_RX (copied) per file. B: a broader pattern for write/launch sites WRITE_RX does not match."""
import re
from k2paths import P, lines, out_utf8
out_utf8()
WRITE_RX = re.compile(r"\.write_text\(|\.write_bytes\(|\bopen\([^)\n]*['\"][wax]b?\+?['\"]|json\.dump\(|\.mkdir\("
                      r"|py_compile\.compile\(|\bshutil\.|os\.replace\(|os\.rename\(")
BROAD = re.compile(r"subprocess|Popen|os\.system|sys\.executable|\.write\(|tempfile|makedirs|unlink\(|\.touch\(|rmtree"
                   r"|mkstemp|\.open\(|copyfile|copy2|dont_write_bytecode|PYTHONDONTWRITEBYTECODE|\"-B\"|'-B'")
pyk = [k for k, (p, _) in P.items() if p.endswith(".py")]
for k in pyk:
    L = lines(k)
    a = [i for i, l in enumerate(L, 1) if WRITE_RX.search(l)]
    b = [(i, l.strip()[:110]) for i, l in enumerate(L, 1) if BROAD.search(l) and not WRITE_RX.search(l)
         and not l.strip().startswith("#")]
    print("%s A=%s" % (k, a))
    for i, s in b[:14]:
        print("   B %d: %s" % (i, s))
    if len(b) > 14:
        print("   B ... %d more" % (len(b) - 14))
