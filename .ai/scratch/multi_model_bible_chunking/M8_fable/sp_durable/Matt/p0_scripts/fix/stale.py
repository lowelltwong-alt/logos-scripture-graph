"""Every sentence outside the recut rows that names a seam given up, a seam newly made, an old span of a recut row, or a writer's own row number. usage: stale.py ROWS OUT.json"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); R = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").split("\n") if l.strip()]; A = {r["decision_id"][-3:]: r for r in R}
REC = "001 002 003 040 063 073 074 094 095 106 107 128 129 155 156 162 163 165 166 172 173".split(); D = r"[-–—]"; W = "of the row|row"
gone = ["1:6/1:7", "1:11/1:12", "12:24/12:25", "14:27/14:28", "16:16/16:17", "20:7/20:8", "24:3/24:4", "24:42/24:43", "25:5/25:6", "25:45/25:46"]; new = ["7:27/7:28", "10:42/11:1", "24:2/24:3", "25:46/26:1"]
pats = {}
for s in gone: pats["seam given up " + s] = re.escape(s) + r"|" + re.escape(s.replace("/", " / "))
for s in new: pats["new seam " + s] = re.escape(s)
for k in REC:
    a, b = [x.split(".")[1:] for x in A[k]["span"].split("-")]; e = "%s:%s" % tuple(b); short = r"(?:%s|%s)" % (b[1], re.escape(e)) if a[0] == b[0] else re.escape(e); pats["old span of %s" % k] = r"(?<![\d:])%s%s%s(?![\d:])" % (re.escape("%s:%s" % tuple(a)), D, short)
pats["a writer's own row number"] = r"\b[Rr]ows? \d{1,2}\b(?!:)"; pats["a decision id"] = r"\bM8-Matt-\d{3}\b|\bW\d\d-\d{1,3}\b"; pats["D1"] = r"\bD1\b"; out = []
def leaves(v, p):
    if isinstance(v, str): yield p, v
    elif isinstance(v, list):
        for i, x in enumerate(v): yield from leaves(x, "%s[%d]" % (p, i))
for r in R:
    k = r["decision_id"][-3:]
    for f, v in r.items():
        if f in ("decision_id", "span", "writer_decision_id", "writer_attempt_id", "writer_part", "review_status", "strong_or_hebrew_tags_used"): continue
        for p, s in leaves(v, f):
            for q in re.split(r"(?<=[.;])\s+(?=[A-ZΑ-Ω\"0-9])", s):
                for n, x in pats.items():
                    if re.search(x, q) and not (k in REC and not n.startswith(("a writer", "a decision", "D1"))): out.append({"row": k, "field": p, "hit": n, "sentence": q})
Path(sys.argv[2]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8"); print(len(out))
for x in out: print(x["row"], x["field"], "|", x["hit"], "|", x["sentence"][:230])
