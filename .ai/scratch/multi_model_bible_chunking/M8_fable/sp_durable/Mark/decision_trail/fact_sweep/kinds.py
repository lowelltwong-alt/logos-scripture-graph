"""Every instance, over all rows, of each kind of fault on the fix list. usage: kinds.py ROWS"""
import json, re, sys
R = [json.loads(x) for x in open(sys.argv[1], encoding="utf-8") if x.strip()]; F = ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "observed_substrate_signals", "boundary_evidence_refs")
S = []
for r in R:
    for k in F:
        z = r.get(k)
        for z in ([z] if isinstance(z, str) else z or []):
            for s in re.split(r"(?<=[.;])\s+(?=[A-Z\d])", str(z)): S.append((r["decision_id"], k, s))
num = r"(?:\d+|two|three|four|five|six|seven|eight|nine|ten|twelve)"
K = {"bare (REPORTED) or (MEASURED)": lambda k, s: k != "boundary_evidence_refs" and re.search(r"\((REPORTED|MEASURED)\)", s),
     "background knowledge, but not ASSUMED": lambda k, s: re.search(r"\b(reception|church fathers?|patristic|lectionary|tradition(?:al)?|commentators?|scholars?|rabbinic|Josephus|historically|in antiquity)\b", s, re.I) and "ASSUMED" not in s,
     "raw book key": lambda k, s: re.search(r"\b[1-3A-Z][A-Z]{2}\.\d+\.\d+", s),
     "count with no edition": lambda k, s: "MEASURED" in s and re.search(r"\b%s (?:times|places|occurrences|verses)\b|\b(?:once|twice|no second place|nowhere else|only place)\b" % num, s) and not re.search(r"\bRP\b|SBLGNT|both (?:witnesses|editions|texts)|either (?:witness|edition)|both", s),
     "loose 'continuation'": lambda k, s: re.search(r"\bcontinuation\b", s), "'traced to' with no source": lambda k, s: re.search(r"traced to|goes back to|alludes? to|echo(?:es)? of", s) and not re.search(r"lexical_layer|Abbott|web:|strategy|the parsed text", s)}
for n, f in K.items():
    h = [x for x in S if f(x[1], x[2])]; print("##", n, len(h))
    for d, k, s in h[:24]: print("  ", d, k[:10], "|", s[:210])
