"""Write merged +-K windows around every residual line (run1) of the named tools to work/windows.txt.
Args: K tool [tool ...] [--extra tool:a-b ...]. Also prints Acts 28:31, 9:19, 2:3 WEB text lengths."""
import sys
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T2\work"
K = int(sys.argv[1])
args = sys.argv[2:]
extra = []
if "--extra" in args:
    i = args.index("--extra")
    extra, args = args[i + 1:], args[:i]
flag = {}
for l in open(W + r"\residual.run1.txt", encoding="utf-8"):
    if ":" in l:
        t, n = l.split(":", 2)[:2]
        flag.setdefault(t, set()).add(int(n))
out = []
for t in args:
    lines = open(W + "\\pass1_base\\" + t, encoding="utf-8").read().split("\n")
    want = set()
    for n in flag.get(t, ()):
        want |= set(range(max(1, n - K), min(len(lines), n + K) + 1))
    for e in extra:
        et, r = e.rsplit(":", 1)
        if et == t:
            a, b = map(int, r.split("-"))
            want |= set(range(a, min(b, len(lines)) + 1))
    out.append("=== %s (%d lines)" % (t, len(lines)))
    last = None
    for n in sorted(want):
        if last is not None and n != last + 1:
            out.append("  ...")
        out.append("%d%s|%s" % (n, "*" if n in flag.get(t, ()) else "", lines[n - 1][:230]))
        last = n
open(W + r"\windows.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print(len(out), "lines written")
