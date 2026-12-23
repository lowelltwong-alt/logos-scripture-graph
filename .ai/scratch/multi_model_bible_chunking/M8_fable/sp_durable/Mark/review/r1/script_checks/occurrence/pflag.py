"""Keep only the paragraph clauses whose verses do not all carry the mark the clause names (or do carry it, in a clause that denies it)."""
import re, sys
sys.stdout.reconfigure(encoding="utf-8"); n = k = 0
for l in open(sys.argv[1], encoding="utf-8"):
    if "|" not in l: continue
    s = l.split("|", 1)[1].strip()
    for c in re.split(r";|, and (?=(?:RP|the WEB|WEB|at \d+:\d+ (?:the|RP)|no ))|, but |, while |, where |, though ", s):
        rp = bool(re.search(r"\bRP\b|pilcrow", c)); web = bool(re.search(r"\bWEB\b|(?<!RP )paragraph start", c)); foot = "footnote" in c
        neg = bool(re.search(r"(?i)\bno\b|\bnone\b|without|neither|\bnot\b|does not|silent|has none", c)); v = re.findall(r"(\d+:\d+)\[([RWrwF0]+)\]", c)
        if not v or not (rp or web or foot): continue
        n += 1
        for x, fl in v:
            hasR, hasW, hasF = ("R" in fl or "r" in fl), ("W" in fl or "w" in fl), "F" in fl
            want = [h for h, on in ((hasR, rp), (hasW, web), (hasF, foot)) if on]
            if (not neg and not all(want)) or (neg and all(want)): k += 1; print(x, fl, "NEG" if neg else "", "|", c.strip()[:260]); break
print(n, k)
