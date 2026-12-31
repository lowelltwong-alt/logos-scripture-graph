import sys; sys.path.insert(0, sys.argv[1]); from story_facts import *
cl = lambda x: re.sub(r" ?\((?:INFERRED|EXTRACTED|RP|WEB|SBLGNT|MEASURED)\)|(?:rp|web|sbl):Luke\.", "", x)
for i in "034 039 045 046 057 063 085 095 104 122 127 148 079".split():
    s = [cl(x) for f in ("boundary_rationale", "strongest_rejected_alternative", "device_notes") for x in re.split(r"(?<=[.])\s+(?=[A-Z])", R[i][f]) if re.search(r"\b([Dd]oubt\w*|weak\w*|light|soft\w*|thin\w*|confidence|grad\w+|medium|low|looks? back)\b", x)]
    print(i, "ROW:", " / ".join(s)[:420]); [print("   ", w, V[w][i]["closeness"], (V[w][i].get("note") or "-")[:230]) for w in V if i in "034 079 095 127 104".split()]
    if i in ("122", "148", "085", "039"): print("    STORY:", D[i]["story"][-420:])
