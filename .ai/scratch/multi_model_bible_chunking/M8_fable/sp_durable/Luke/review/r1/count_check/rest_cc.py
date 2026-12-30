import json, re, sys
D = [o for o in json.load(open(sys.argv[1], encoding="utf-8")) if not o["g"] and not o["greek"]]; a, b = int(sys.argv[2]), int(sys.argv[3])
cl = lambda s: re.sub(r"\s*\((?:EXTRACTED|MEASURED|REPORTED|INFERRED|ASSUMED|RP|WEB|SBLGNT)\)|\b(?:rp|web|sbl):Luke\.", "", s)
W = re.compile(r"\b(?:once|twice|\d+ times?|(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve) times|nowhere|no other|first time|last time|occurs?|recurs?|unique|counted|found|in all)\b", re.I)
X = [o for o in D if not W.search(o["s"])]; print(len(X))
for i, o in enumerate(X[a:b], a): print(i, o["id"], o["field"][:4], cl(o["s"])[:210])
