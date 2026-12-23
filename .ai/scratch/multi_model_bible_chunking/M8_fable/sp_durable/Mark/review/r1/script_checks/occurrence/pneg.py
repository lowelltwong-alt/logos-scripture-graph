import re, sys
sys.stdout.reconfigure(encoding="utf-8"); shown = set(re.sub(r"^.*?\| ", "", l).strip()[:80] for l in open(sys.argv[2], encoding="utf-8")); n = 0
for l in open(sys.argv[1], encoding="utf-8"):
    if "|" not in l: continue
    s = l.split("|", 1)[1].strip()
    if re.search(r"(?i)\bno\b|\bnone\b|without|neither|\bnot\b|does not|silent|has none", s) and len(re.findall(r"\d+:\d+\[", s)) > 1 and not any(s.find(x[:60]) >= 0 for x in shown if x):
        n += 1; print(re.sub(r"\((rp|sbl|web) [^)]*\)", "", s)[:235])
print(n)
