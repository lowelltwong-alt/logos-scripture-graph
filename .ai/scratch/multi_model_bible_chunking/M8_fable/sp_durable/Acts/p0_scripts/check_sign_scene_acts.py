"""Every sign note that names a verse with words, whatever the wording: do the words fit a word that stands inside a sign (IN), only a word on which the editions differ (NEAR), or neither (SCENE)?
Reads only. usage: scene.py SP ROWS OUT.jsonl"""
import json, re, sys
from collections import Counter
from pathlib import Path
SP, ROWS, OUT = sys.argv[1:4]
src = (Path(SP) / "Acts/p0_scripts/check_signs_and_forms_acts.py").read_text(encoding="utf-8")
a = '        strict = [(pr, x) for pr, x in segs if pr in STRICT]'
assert src.count(a) == 1, "the checker has another shape"
src = src.replace(a, '        for pr, x in segs:\n            ds[:] = described(x); k = "IN" if fits(inside, True) else "NEAR" if fits(near, True) else "SCENE"; yield k, v, (pr + " | " if not x.startswith(pr) else "") + x, "%d || %s" % (len(g), ctx)\n        continue\n' + a).split("\nsys.exit(main()")[0]
g = {"__name__": "scene", "__doc__": "", "__file__": str(Path(SP) / "Acts/p0_scripts/check_signs_and_forms_acts.py")}; exec(compile(src, "checker", "exec"), g)
def walk(x, p=""):
    if isinstance(x, str): yield p, x
    elif isinstance(x, dict):
        for k, y in x.items(): yield from walk(y, p + "/" + k)
    elif isinstance(x, list):
        for y in x: yield from walk(y, p + "[]")
c, out, rows = Counter(), [], set()
for l in open(ROWS, encoding="utf-8"):
    r = json.loads(l)
    for p, t in walk(r):
        for s in re.split(r"(?<=[.\]])\s+(?=[A-Z])", t):
            for k, v, d, x in g["signs"](s):
                c[k] += 1
                if k in ("SCENE", "NEAR"): rows.add(r["decision_id"]) if k == "SCENE" else None
                out.append({"row": r["decision_id"], "field": p, "kind": k, "verse": "%d:%d" % v, "words": d, "signed": x})
Path(OUT).write_text("".join(json.dumps(o, ensure_ascii=False) + "\n" for o in out), encoding="utf-8", newline="\n")
print(dict(c), "| rows with a SCENE note:", len(rows))
