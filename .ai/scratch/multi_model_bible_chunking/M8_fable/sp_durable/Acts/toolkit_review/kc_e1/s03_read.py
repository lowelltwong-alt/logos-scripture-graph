"""Bounded reader. Ops separated by '::'.
  grep REL REGEX [MAX]      line numbers + text (truncated 200) of matching lines
  range REL START END       lines START..END (at most 120)
  ctx REL NEEDLE BEFORE AFTER   char window around every occurrence of NEEDLE (\\n escapes allowed)
  pos REL NEEDLE            char offsets + line numbers of occurrences
REL is relative to sp_durable.
"""
import sys, os, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
def load(rel):
    return open(os.path.join(SP, rel), encoding="utf-8", newline="").read()
args = sys.argv[1:]
ops, cur = [], []
for a in args:
    if a == "::":
        ops.append(cur); cur = []
    else:
        cur.append(a)
if cur: ops.append(cur)
for op in ops:
    kind, rel = op[0], op[1]
    txt = load(rel)
    print("=====", kind, rel, *op[2:])
    if kind == "grep":
        rx = re.compile(op[2]); mx = int(op[3]) if len(op) > 3 else 40
        n = 0
        for i, l in enumerate(txt.split("\n"), 1):
            if rx.search(l):
                n += 1
                if n <= mx: print("%5d: %s" % (i, l[:200]))
        print("hits:", n)
    elif kind == "range":
        s, e = int(op[2]), int(op[3])
        assert e - s + 1 <= 120
        ls = txt.split("\n")
        for i in range(s, min(e, len(ls)) + 1):
            print("%5d: %s" % (i, ls[i - 1]))
    elif kind == "ctx":
        nd = op[2].replace("\\n", "\n"); b, a = int(op[3]), int(op[4])
        i = txt.find(nd); k = 0
        while i >= 0 and k < 6:
            print("@%d line %d: %r" % (i, txt[:i].count("\n") + 1, txt[max(0, i - b):i + len(nd) + a]))
            i = txt.find(nd, i + 1); k += 1
        print("occurrences:", txt.count(nd))
    elif kind == "pos":
        nd = op[2].replace("\\n", "\n")
        i = txt.find(nd); out = []
        while i >= 0:
            out.append((i, txt[:i].count("\n") + 1)); i = txt.find(nd, i + 1)
        print(out)
