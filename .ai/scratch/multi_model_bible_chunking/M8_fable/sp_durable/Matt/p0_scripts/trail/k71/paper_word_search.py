"""Word search of built papers: the shared library, its folder, M9, PR 254 (R220), and K70 or another reader's finding. usage: r220.py FILE..."""
import re, sys
P = re.compile(r"shared[ _-]library|logos_shared|\bM9\b|PR ?254|/pull/254|\bK70\b|k70|\bK7[123]\b", re.I)
for p in sys.argv[1:]:
    t = open(p, encoding="utf-8").read(); print(p.replace("\\", "/").split("/")[-1], len(t), sorted({m.group(0) for m in P.finditer(t)}))
