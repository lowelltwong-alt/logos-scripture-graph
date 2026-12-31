"""Every sentence of every row that speaks of SBLGNT's signs or variants, with the words the signs really stand on in the verses it names.
usage: signs.py SP_MATT ROWS OUT.json"""
import json, re, sys
from pathlib import Path
B = Path(sys.argv[1]); SG = "⸀⸁⸂⸃⸄⸅"; V = {}
for l in (B / "Matt_sbl.txt").read_text(encoding="utf-8").splitlines():
    m = re.match(r"Matt\.(\d+)\.(\d+)\t(.*)", l)
    if m: V["%s:%s" % m.groups()[:2]] = m[3]
def signed(t):
    o = []; w = t.split(); i = 0
    while i < len(w):
        x = w[i]
        if "⸂" in x or "⸄" in x:
            j = i
            while j < len(w) and not ("⸃" in w[j] or "⸅" in w[j]): j += 1
            o.append(" ".join(w[i:j + 1])); i = j + 1; continue
        if "⸀" in x or "⸁" in x: o.append(x)
        i += 1
    return o
SV = {v: signed(t) for v, t in V.items() if any(c in t for c in SG)}
rows = [json.loads(x) for x in Path(sys.argv[2]).read_text(encoding="utf-8").splitlines() if x.strip()]; K = re.compile(r"\bsigns?\b|\bsigned\b|\bsiglum|\bsigla|variant|⸀ |apparatus|\bmark(?:s|ed)?\b.{0,30}(?:reading|variation|editions)", re.I); out = []
for r in rows:
    for f, v in r.items():
        if f in ("decision_id", "span", "book"): continue
        for x in (v if isinstance(v, list) else [v]):
            if not isinstance(x, str): x = json.dumps(x, ensure_ascii=False)
            for s in re.split(r"(?<=[.;!?])\s+(?=[A-Z(\"“])", x):
                if K.search(s) and re.search(r"SBL|sbl|sign|variant|sigl", s): out.append({"row": r["decision_id"][-3:], "span": r["span"], "field": f, "s": s, "refs": sorted(set(re.findall(r"\b(\d+:\d+)\b", re.sub(r"Matt\.(\d+)\.(\d+)", r"\1:\2", s))), key=lambda z: tuple(map(int, z.split(":"))))})
json.dump({"signed": SV, "sentences": out}, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=1); print("verses with a sign", len(SV), "| signs", sum(map(len, SV.values())), "| sentences", len(out), "| rows", len({x["row"] for x in out}), "| chars", sum(len(x["s"]) for x in out))
