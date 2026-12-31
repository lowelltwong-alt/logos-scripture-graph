import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); R = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").split("\n") if l]
def leaves(x, p=""):
    if isinstance(x, str): yield p, x
    elif isinstance(x, dict):
        for k, v in x.items(): yield from leaves(v, p + "." + k if p else k)
    elif isinstance(x, list):
        for v in x: yield from leaves(v, p)
SPL = re.compile(r"(?<=[.;])\s+(?=[A-Zα-ωΑ-Ω\"“])"); ED = re.compile(r"SBL|\bboth editions|two editions|either edition|both Greek|neither edition|no edition|editions")
out = []
for r in R:
    for p, s in leaves(r):
        for t in SPL.split(s):
            if ED.search(t) and not re.search(r"CC BY|attribution terms", t): out.append({"id": r["decision_id"], "span": r["span"], "field": p, "s": t})
fam = [("differ_wording", r"differ|disagree|reads?\b.*(?:where|for RP|against)|against RP|lacks?\b|missing|absent|omits?|not in SBL|without|has no\b|does not (?:have|print|read)|adds?\b|reversed|other order|instead|in place of|only in RP|RP (?:alone|only)|SBLGNT (?:alone|only)"),
       ("sign", r"\bsign|⸀|⸂|⸄|⸆|⸋|apparatus|mark"), ("same", r"\bboth\b|same|agree|identical|alike|neither|either"), ("paragraph", r"paragraph|pilcrow|punctuat|period|full stop|comma|raised point|semicolon|dash|print|bracket")]
c = collections.Counter(); 
for o in out: o["fam"] = [n for n, q in fam if re.search(q, o["s"])] or ["other"]; c.update(["+".join(o["fam"])])
Path(sys.argv[2]).write_bytes(("\n".join(json.dumps(o, ensure_ascii=False) for o in out) + "\n").encode("utf-8")); print(len(out), c.most_common())
def frame(s): return re.sub(r"\s+", " ", re.sub(r"\((?:MEASURED|EXTRACTED|REPORTED|INFERRED)[^)]*\)", "", re.sub(r"\d+(?::\d+)?(?:[-,] ?\d+(?::\d+)?)*", "#", re.sub(r"(?:rp|sbl|web):Matt[.\d]+", "@", re.sub(r"[\"“][^\"”]*[\"”]", "Q", re.sub(r"[Ͱ-Ͽἀ-῿⸀-⸆⸋⸌]+", "g", s)))))).strip()
f = collections.Counter(frame(o["s"]) for o in out); print(len(f)); [print(n, x[:170]) for x, n in f.most_common(28)]
