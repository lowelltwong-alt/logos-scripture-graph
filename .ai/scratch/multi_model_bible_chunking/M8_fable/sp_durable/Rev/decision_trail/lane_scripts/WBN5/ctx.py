import sys, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
L = open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n")
# usage: ctx.py <width> <line:pattern> ...
w = int(sys.argv[1])
for a in sys.argv[2:]:
    n, pat = a.split(":", 1)
    line = L[int(n) - 1]
    for m in re.finditer(re.escape(pat), line):
        s = max(0, m.start() - w); e = min(len(line), m.end() + w)
        print("L%s[%d:%d]: %s" % (n, s, e, line[s:e]))
        print()
