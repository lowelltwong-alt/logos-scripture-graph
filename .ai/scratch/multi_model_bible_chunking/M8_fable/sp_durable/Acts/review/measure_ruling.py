"""Ported from Luke/review/measure_ruling.py (2026-12-21) for Acts; it uses Acts' own read_coverage.py. What the judge was shown, and in what order, from the harness record (R48, R53). Shares: the case, the rules, the rows, and RP, SBLGNT and WEB each (over the text file and the
places quoted in full in the case). Order: FIRST.json must be written before any line of the case is shown, and ANSWERS.json before any line of the rows. Same measure as read_coverage.py. A line that stands in more
than one packet file proves nothing about order and is left out of the order test.
Exit 1 if a share is under 99% or the order is broken. usage: measure_ruling.py RECORD.jsonl PACKET_DIR OUT.json"""
import collections, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, str(Path(__file__).resolve().parent))
import read_coverage as rc  # noqa: E402
rec, D = Path(sys.argv[1]).read_text(encoding="utf-8"), Path(sys.argv[2]); seen = rc.shown(rec); T = collections.defaultdict(lambda: [0, 0]); miss = []
F = {n: (D / ("RULING_%s.md" % n)).read_text(encoding="utf-8").split("\n") for n in ("text", "case", "rules", "rows")}
for n, L in F.items():
    for i, line in enumerate(L, 1):
        k = next(("%s %s" % (n, x) for x in ("RP", "SBL", "WEB") if n in ("text", "case") and line.startswith(x + ": ")), None) or n  # Acts: RP, SBLGNT and WEB counted apart in the text file and in the case
        for p in rc.pieces(line): ok = p in seen; T[k][0] += len(p); T[k][1] += len(p) if ok else 0; miss += [] if ok else ["%s:%d" % (n, i)]
sh = {k: round(v[1] / v[0], 4) for k, v in T.items() if v[0]}
own = {n: {p for line in F[n] if not line.startswith(("RP: ", "SBL: ", "WEB: ")) for p in rc.pieces(line) if len(p) > 40} for n in ("case", "rows")}
else_ = lambda n: "\n".join(rc.sq(line) for m in F if m != n for line in F[m]); own = {n: {p for p in own[n] if p not in else_(n)} for n in own}; step, first_shown, writes, used = 0, {}, collections.defaultdict(list), set()  # noqa: E731
for line in rec.split("\n"):
    try: r = json.loads(line)
    except ValueError: continue
    c = (r.get("message") or {}).get("content")
    for b in c if isinstance(c, list) else []:
        if not isinstance(b, dict): continue
        k = (b.get("type"), b.get("id") or b.get("tool_use_id"))
        if k[1] in (None, "") or k in used: continue   # the harness record repeats steps, without a time
        used.add(k); step += 1
        if b.get("type") == "tool_use":
            x = json.dumps(b.get("input"), ensure_ascii=False)
            for n in ("FIRST.json", "ANSWERS.json", "AFTER_ROWS.json"):
                if n in x and (b.get("name") in ("Write", "Edit") and str((b["input"]).get("file_path", "")).endswith(n) or re.search(r">\s*\S*%s|write_\w+|open\([^)]*%s[^)]*['\"][wxa]" % (n, n), x)): writes[n].append([step, r.get("timestamp")])
        if b.get("type") == "tool_result":
            t = b.get("content"); t = rc.sq(t if isinstance(t, str) else " ".join(y.get("text", "") for y in t or [] if isinstance(y, dict)))
            for n in own:
                if n not in first_shown and any(p in t for p in own[n]): first_shown[n] = [step, r.get("timestamp")]
g = lambda a, b: bool(writes[a]) and b in first_shown and writes[a][0][0] < first_shown[b][0]  # noqa: E731
order = {"FIRST.json written before the case was shown": g("FIRST.json", "case"), "ANSWERS.json written before the rows were shown": g("ANSWERS.json", "rows"), "FIRST.json written once": len(writes["FIRST.json"]) == 1}
o = {"schema": "m8_acts_ruling_measured.v1", "shares_shown": sh, "not_shown": sorted(set(miss))[:40], "order": order, "writes": writes, "first_shown": first_shown, "limit": "It shows what was displayed and when, never whether it was weighed."}
with open(sys.argv[3], "xb") as fh: fh.write((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({"shares": sh, "order": order, "writes": writes, "first_shown": first_shown})); sys.exit(0 if min(sh.values()) >= 0.99 and all(order.values()) else 1)
