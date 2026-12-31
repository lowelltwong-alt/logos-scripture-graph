"""R48/R53 for a confirm reader: how much of RP, of SBLGNT, of WEB and of the rows its tool results showed it, each apart, from the run's own record. Same measure as read_coverage.py; the lowest of the four over the whole sitting is least_share_shown.
usage: confirm_shares.py RECORD.jsonl PACKET_DIR TODO.json OUT.json   (exit 1 if any of the four is under 0.99)"""
import collections, json, sys
from pathlib import Path
sys.path.insert(0, "Matt/review"); import read_coverage as rc
rec, pk, todo, out = sys.argv[1:5]; seen = rc.shown(Path(rec).read_bytes().decode("utf-8")); T = collections.defaultdict(lambda: [0, 0]); by, miss = {}, []
for p in json.loads(Path(todo).read_text(encoding="utf-8"))["parts"]:
    n = p["part"]; Q = collections.defaultdict(lambda: [0, 0]); verse = ""
    for kind in ("text", "rows"):
        for line in (Path(pk) / ("P%02d_%s.md" % (n, kind))).read_text(encoding="utf-8").split("\n"):
            if line.startswith("## "): verse = line[3:].strip()
            k = next((x for x in ("RP", "SBL", "WEB") if line.startswith(x + ": ")), None) if kind == "text" else "rows"
            if not k: continue
            for x in rc.pieces(line):
                ok = x in seen
                for t in (T, Q): t[k][0] += len(x); t[k][1] += len(x) if ok else 0
                if not ok: miss.append((n, kind, verse[:24], k))
    by[n] = {k: round(v[1] / v[0], 4) for k, v in Q.items()}
A = {k: round(v[1] / v[0], 4) for k, v in T.items()}; d = {"schema": "matt_confirm_shares.v1", "run": Path(rec).stem, "how": "MEASURED by p0_scripts/fix/confirm_shares.py from the run's own record: the share of 80-character pieces of each file that stand in a tool result. It shows what was displayed, not whether it was weighed.", "shares": A, "least_share_shown": min(A.values()), "by_part": by, "not_shown": sorted(set(miss))[:60]}
Path(out).open("xb").write((json.dumps(d, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(A, "least", d["least_share_shown"], "lowest part", min((min(v.values()), n) for n, v in by.items()), "pieces missing", len(miss)); sys.exit(d["least_share_shown"] < .99)
