"""wbt_facts.py: the facts the last job states, measured again: every Greek string at its verse, every sentence on a Byzantine paragraph start, the bare ordinals, the verses where the editions are said to differ."""
import json, re, sys, unicodedata
from pathlib import Path
R = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"); tx = lambda n: {l.split("\t")[0]: l.split("\t", 1)[1] for l in (R / n).read_text(encoding="utf-8").splitlines() if l.startswith("Rev.")}
RP, SB = tx("Rev_rp.txt"), tx("Rev_sbl.txt"); d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); P = {x[4:].replace(".", ":") for x in json.loads((R / "pmarks_Rev.json").read_text(encoding="utf-8"))["rp_paragraph_starts"]}
n = bad = 0; G = re.compile(r"((?:[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e7f\u0300-\u036f\u02bc\u2019]+[,.;\u00b7]?\s?)+)\s?\((rp|sbl):(Rev\.\d+\.\d+)\)")
for a in d["answers"]:
    for k in ("the_decision_rests_on", "what_would_change_it", "what_the_rival_would_need"):
        for g, w, v in G.findall(a[k]):
            n += 1; t = (RP if w == "rp" else SB)[v]
            if g.strip() not in t: bad += 1; print("NOT FOUND", a["verses"], w, v, g)
print("Greek strings", n, "not found", bad); print("paragraph starts, 9:14 to 11:13:", sorted(x for x in P if x.split(":")[0] in ("10",) or x in ["9:%d" % i for i in range(14, 22)] + ["11:%d" % i for i in range(1, 14)]))
for c in range(1, 23): print(c, sorted((int(x.split(":")[1]) for x in P if x.split(":")[0] == str(c))), end="; ")
print(); print({v: " ".join(RP[v].split()[:6]) for v in ("Rev.8.7", "Rev.8.8", "Rev.16.3", "Rev.16.4", "Rev.16.8", "Rev.16.10", "Rev.16.12", "Rev.16.17")})
