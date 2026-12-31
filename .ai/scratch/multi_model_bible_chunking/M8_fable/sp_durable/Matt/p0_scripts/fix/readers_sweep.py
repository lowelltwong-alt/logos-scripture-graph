"""Any sentence that says what readers, churches, scholars or traditions hold, in any field of any row. usage: readers_sweep.py ROWS OUT.json"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
X = re.compile(r"\b(readers?|reception|commentar\w+|commentator\w*|interpreters?|interpretations?|interpretive|scholar\w*|tradition(?!s? of the elders|s? of (?:the )?elders)\w*|church(?:es)?|denomination\w*|protestant|catholic|orthodox|reformed|reformers?|patristic|fathers' |jewish|rabbinic|liturg\w+|creed\w*|theolog\w+|doctrin\w+|preterist|futurist|calvin\w*|luther\w*|augustin\w+|divided (?:locus|reading|ways|in)|divided|disputed|dispute|contested|debated|controvert\w+|(?:some|many|most|others) (?:take|read|hold|see|understand|think)|(?:is|are) (?:often|commonly|sometimes|usually|widely) \w+|locus|loci)\b", re.I); out = []
def leaves(v, p):
    if isinstance(v, str): yield p, v
    elif isinstance(v, list):
        for i, x in enumerate(v): yield from leaves(x, "%s[%d]" % (p, i))
for l in Path(sys.argv[1]).read_text(encoding="utf-8").split("\n"):
    if not l.strip(): continue
    r = json.loads(l)
    for f, v in r.items():
        for p, s in leaves(v, f):
            for q in re.split(r"(?<=[.;])\s+(?=[A-ZΑ-Ω\"0-9])", s):
                h = sorted({m.group(0).lower() for m in X.finditer(q)})
                if h: out.append({"row": r["decision_id"][-3:], "field": p, "words": h, "sentence": q})
Path(sys.argv[2]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8"); D = set("004 025 027 031 078 089 107 110 119 122 149 160 161 172 173 179 195 200".split()); print(len(out), "sentences;", sum(x["row"] in D for x in out), "in the 18 known rows")
for x in out:
    if x["row"] not in D or x["field"].startswith(("boundary", "strongest", "observed", "liter")): print(x["row"], x["field"], x["words"], "|", x["sentence"][:270])
