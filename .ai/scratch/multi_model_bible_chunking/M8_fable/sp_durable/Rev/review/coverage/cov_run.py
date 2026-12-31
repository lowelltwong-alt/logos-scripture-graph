"""R48: what one running or finished run was really shown of the files it had to read whole. cov_run.py AGENT --packets FILE.md... | --rows FILE.jsonl... ; exit 1 if any file is under 99%.
Same measure as read_coverage_rev.py: 80-character pieces of the text against the run's own tool results; the line numbers of the Read tool are taken out."""
import json, sys
from pathlib import Path
from read_coverage_rev import TD, leaves, pieces, rows, shown, sq
agent, mode, files = sys.argv[1], sys.argv[2], sys.argv[3:]; f = [p for p in TD.glob("agent-*%s*.jsonl" % agent)]; assert len(f) == 1, f; seen = shown(f[0]); worst = 1.0; tot = got = 0
for x in map(Path, files):
    T = x.read_text(encoding="utf-8").split("\n") if mode == "--packets" else None; units = {"": T} if T else {r["decision_id"]: list(leaves(r)) for r in rows(x)}; low = {}; a = b = 0
    for k, L in units.items():
        P = [p for t in L for p in pieces(sq(t)) if len(p) >= 12]; n = sum(map(len, P)); g = sum(len(p) for p in P if p in seen); a += n; b += g
        if n and g / n < .99: low[k] = round(g / n, 4)
    tot += a; got += b; s = b / a; worst = min([worst, s] + list(low.values())); print("%-28s %.4f %s" % (x.name, s, low if mode == "--rows" else ""))
print("all %.4f of %d characters | worst %.4f | %s" % (got / tot, tot, worst, "ENOUGH" if worst >= .99 else "UNDER 99%: NOT ACCEPTED")); sys.exit(worst < .99)
