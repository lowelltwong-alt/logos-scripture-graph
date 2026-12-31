import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); av = sys.argv; sys.argv = av[:2]; sys.path.insert(0, str(Path(__file__).parent)); import edition_check as e, occ_check as o
FE = ("case", "gender", "number", "mood", "tense"); D = {}
for w in o.W:
    t = o.by.get(o.val(w, "twin")) if w["witness"] == "rp" else None
    if t:
        a, b = o.val(w, "parse_decoded") or {}, o.val(t, "parse_decoded") or {}; z = lambda x: str(x or "").lower().replace("2nd ", "").strip(); d = {k: (z(a.get(k)), z(b.get(k))) for k in FE if z(a.get(k)) and z(b.get(k)) and z(a.get(k)) != z(b.get(k))}
        if d: D.setdefault(o.vv(w), []).append((w["token"], d))
R = [json.loads(l) for l in Path(av[2]).read_text(encoding="utf-8").split("\n") if l]; P = re.compile(r"pars|label|gender|masculine|neuter|feminine|imperative|subjunctive|indicative|nominative|accusative|aorist")
said = {}; n = 0
for r in R:
    for f, s in o.leaves(r):
        for t in re.split(r"(?<=[.;])\s+(?=[A-Zα-ωΑ-Ω\"“])", s):
            if P.search(t) and re.search(r"SBL|edition|two texts|witnesses", t) and re.search(r"differ|apart|disagree|while|and SBLGNT|both", t):
                n += 1; v = e.refs(" ".join(re.findall(r"\d+:\d+", re.sub(r"Matt\.(\d+)\.(\d+)", r"\1:\2", t))))
                for x in v:
                    if x in D: said.setdefault(x, set()).add(r["decision_id"][-3:])
                if v and not any(x in D for x in v): print("no such difference in the data:", r["decision_id"][-3:], v[:5], t[:300])
print("sentences", n, "verses with a parsing difference that a row speaks of", {k: sorted(v) for k, v in sorted(said.items(), key=lambda z: e.idx[z[0]])})
for v in ("3:5", "5:37", "5:39", "6:13", "8:26", "9:16", "10:26", "11:28", "15:12", "18:14", "19:13", "20:34", "24:33", "25:34", "25:41", "28:11"): print(v, [(a, {k: "%s/%s" % x for k, x in d.items()}) for a, d in D.get(v, [])][:2])
A, B = set(e.key(e.SB["23:13"])), lambda v: set(e.key(e.RP[v])); print("overlap", *[round(len(A & B(v)) / len(A | B(v)), 2) for v in ("23:13", "23:14")])
