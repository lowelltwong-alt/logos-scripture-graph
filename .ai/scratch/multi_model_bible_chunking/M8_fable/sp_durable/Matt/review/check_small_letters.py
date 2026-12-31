"""Two packets made from the same rows, one with the editions' own letters and one in small letters: are the case of Greek letters and the WEB's repeated opening marks the only differences? Also: are the Greek lines the editions' own text, letter for letter apart from case?
usage: check_small_letters.py NORMAL_PACKET SMALL_PACKET RP.txt SBL.txt BOOK"""
import json, re, sys
from pathlib import Path
A, B = map(Path, sys.argv[1:3]); E = []; ch = 0; low = lambda c: c.lower() if c.isupper() or c.istitle() else c; NOTE = " Both Greek texts are set in small letters throughout, and the WEB has an opening quotation mark only where a speech opens; neither says anything about the units."; qd = 0
W = {n: {m[1] + ":" + m[2]: " ".join(m[3].split()) for m in re.finditer(r"^%s\.(\d+)\.(\d+)\t(.*)$" % sys.argv[5], Path(f).read_text(encoding="utf-8"), re.M)} for n, f in (("RP", sys.argv[3]), ("SBL", sys.argv[4]))}; lines = 0
if sorted(f.name for f in A.iterdir()) != sorted(f.name for f in B.iterdir()): E.append("the packets do not hold the same files")
for f in sorted(A.iterdir()):
    x, y = f.read_text(encoding="utf-8"), (B / f.name).read_text(encoding="utf-8")
    if f.name.startswith("todo"):
        X, Y = json.loads(x), json.loads(y); hx, hy = X.pop("files"), Y.pop("files")
        if X != Y or set(hx) != set(hy) or any(hx[k] != hy[k] for k in hx if "_rows" in k): E.append(f.name + ": more than the digests of the text files changed")
        continue
    if "_text" not in f.name:
        if x != y: E.append(f.name + ": changed")
        continue
    if y.count(NOTE) != 1: E.append(f.name + ": the note on small letters is missing")
    L, M = x.split("\n"), y.replace(NOTE, "").split("\n"); at = None
    if len(L) != len(M): E.append(f.name + ": lines came or went"); continue
    for p, q in zip(L, M):
        if p.startswith("## "): at = p[3:]
        g = re.match(r"(RP|SBL): ", p); no = g and p.endswith("(this edition does not print the verse)")
        if p.startswith("WEB: "):
            # the two lines must be alike once opening marks are taken out, and each mark left out must be one the longer line has
            if p.replace("“", "") != q.replace("“", "") or q.count("“") > p.count("“"): E.append("%s %s: more than an opening quotation mark changed in the WEB" % (f.name, at))
            qd += p.count("“") - q.count("“"); op = None
            for c in q[5:]:
                if c == "“" and op: E.append("%s %s: the WEB still repeats an opening mark" % (f.name, at))
                op = True if c == "“" else False if c == "”" else op
            continue
        if not g or no:
            if p != q: E.append("%s %s: a line that is not Greek changed" % (f.name, at))
            continue
        lines += 1; ch += sum(c != d for c, d in zip(p[4:], q[4:]))
        if len(p) != len(q) or p[:len(g[0])] != q[:len(g[0])] or any(d != low(c) for c, d in zip(p[len(g[0]):], q[len(g[0]):])): E.append("%s %s: more than the case changed" % (f.name, at))
        if W[g[1]].get(at) != p[len(g[0]):]: E.append("%s %s: %s is not the edition's text" % (f.name, at, g[1]))
print(json.dumps({"status": "FAIL" if E else "PASS", "greek_lines": lines, "letters_made_small": ch, "repeated_opening_marks_left_out": qd, "errors": E[:8], "count": len(E)}, ensure_ascii=False)); sys.exit(2 if E else 0)
