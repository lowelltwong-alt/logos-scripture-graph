import json, re, sys
G = re.compile(r'[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05][\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05 ,’ʼ·\u0387]*[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05]')
want = sys.argv[2].split(",")
for l in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(l)
    if r["decision_id"] not in want: continue
    print("##", r["decision_id"])
    for f in ("strongest_rejected_alternative", "device_notes"):
        t = G.sub("<G>", r[f]).split("Greek witnesses:")[0]
        t = re.sub(r"(EXTRACTED)\. RP has a 3sg.*|(EXTRACTED)\. RP's relative pronoun.*", "<DEP>", t)
        t = re.sub(r" \((?:rp|sbl|web):Rev\.\d+\.\d+\)", "", t)
        print(" ", f[:4], ":", t)
