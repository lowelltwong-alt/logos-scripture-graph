import sys; from pathlib import Path
s=Path(sys.argv[1]).read_text(encoding="utf-8")
a='"note": "the reader\'s one later answer, asked for after the entry was corrected; the question, the message as sent and the whole reply are in the record"}'
if s.count(a)!=1: sys.exit("REFUSED")
s=s.replace(a,a[:-1]+' + LIMITS(p)}')
b="LATER = {}"
if s.count(b)!=1: sys.exit("REFUSED b")
f='''# R272, points 2 and 3: the limits a reader named itself stand beside its answer, in its own sentences; K6 opened its question file twice.
SAID = {"K17": ("this is not an independent second view",), "K26": ("Two limits apply:",), "K27": ("I am not an independent judge",), "K30": ("this grade depends on reading it with the rest of the entry",), "K32": ("this grade is not an independent check",)}
def LIMITS(p):  # noqa: E302
    import re
    k = p.stem.split("_")[-1]; j = json.loads(p.read_text(encoding="utf-8")); t = ""
    if k in SAID:
        got = [(a["decision_id"], s) for a in j["answers"] for s in re.split(r"(?<=[.!?]) +", a["why"]) if any(w in s for w in SAID[k])]
        if len(got) != 1: raise SystemExit("REFUSED: %s: the limit is found %d times" % (k, len(got)))
        t = ". A limit the reader named itself, on %s: \\u201c%s\\u201d" % got[0]
    if j.get("also_opened"):
        if [o["command"].split()[0] for o in j["also_opened"]] != ["cat"]: raise SystemExit("REFUSED: %s opened something else" % k)
        t += ". It opened its question file twice, first with a plain cat (the view was cut off) and then whole; it opened nothing else (accepted: ruling R272, point 2)"
    return t
'''
s=s.replace(b,f+b)
with open(sys.argv[2],"xb") as o: o.write(s.encode("utf-8"))
