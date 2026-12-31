"""How much of each packet a reader lane really had in front of it, measured from the harness record of the lane, not from what the lane says.
Every line of Tnn.md (the text files) and Pnn_rows.md is cut into pieces of 80 characters; a piece counts as seen if it stands in any tool result the lane got
back. Reading through one's own filter script counts for what the filter let through. It shows what was displayed, never whether it was weighed.
Prints per packet the share seen, and per row (and per headed part of a row) what was not. Exit 1 if any packet is under --need (default 0.99).
usage: read_coverage.py RECORD.jsonl --sp SP/Acts/review --texts 1-4 --packets 1-4 [--joins 91-91] [--need 0.99] [--json OUT]
       read_coverage.py --selftest"""
import argparse, json, re, sys, collections
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sq = lambda s: re.sub(r"\s+", " ", s).strip()


def shown(rec):
    out = []
    for line in rec.split("\n"):
        try: r = json.loads(line)
        except ValueError: continue
        c = (r.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if isinstance(b, dict) and b.get("type") == "tool_result":
                t = b.get("content"); out.append(sq(t if isinstance(t, str) else " ".join(x.get("text", "") for x in t or [] if isinstance(x, dict))))
    return "\n".join(out)


def pieces(line, n=80):
    s = sq(line); return [s[i:i + n] for i in range(0, len(s), n)] if len(s) >= 12 else []


def cover(text, seen):
    tot = got = 0; row, part = "head", ""; miss = collections.defaultdict(lambda: [0, 0])
    for line in text.split("\n"):
        m = re.match(r"## (M8-\w+-\d+|\S.*)", line)
        if m: row, part = m.group(1)[:24], ""
        h = re.match(r"\*\*([^*]+)\*\*", line)
        if h: part = h.group(1)[:28]
        for p in pieces(line):
            tot += len(p); ok = p in seen; got += len(p) if ok else 0; k = miss[(row, part)]; k[0] += len(p); k[1] += 0 if ok else len(p)
    return got / tot if tot else 1.0, {k: v for k, v in miss.items() if v[1]}


def selftest():
    t = "# x\n## M8-Acts-001 Acts 1:1\n**Reason**\n" + "abcdefghij klmno " * 30 + "\n**Evidence**\n" + "zyxwvutsr qponm " * 30 + "\n"
    rec = lambda s: json.dumps({"message": {"content": [{"type": "tool_result", "content": [{"type": "text", "text": s}]}]}})
    a, m = cover(t, shown(rec(t))); b, n = cover(t, shown(rec(t.split("**Evidence**")[0]))); c, _ = cover(t, shown(json.dumps({"message": {"content": [{"type": "text", "text": t}]}})))
    num = "\n".join("%6d\t%s" % (i, l) for i, l in enumerate(t.split("\n"))); d, _ = cover(t, shown(rec(num)))
    ok = a == 1 and not m and .4 < b < .6 and list(n) == [("M8-Acts-001", "Evidence")] and c == 0 and d == 1
    print("selftest", "PASS" if ok else "FAIL", a, round(b, 3), c, d); return 0 if ok else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv: sys.exit(selftest())
    ap = argparse.ArgumentParser(); ap.add_argument("record"); ap.add_argument("--sp", required=True); ap.add_argument("--texts"); ap.add_argument("--packets"); ap.add_argument("--joins"); ap.add_argument("--need", type=float, default=.99); ap.add_argument("--json"); a = ap.parse_args()
    seen = shown(Path(a.record).read_bytes().decode("utf-8")); bad, rep = 0, {}
    for rng, d, form in ((a.texts, "r1/texts", "T%02d.md"), (a.packets, "r1/packets", "P%02d_rows.md"), (a.joins, "r1/joins/packets", "P%02d_rows.md")):
        if not rng: continue
        lo, hi = map(int, rng.split("-"))
        for n in range(lo, hi + 1):
            for f in [form % n]:
                s, m = cover((Path(a.sp) / d / f).read_text(encoding="utf-8"), seen); parts = collections.Counter()
                for (r, p), v in m.items(): parts[p] += v[1]
                rows = sorted({r for r, _ in m}); rep[f] = {"share_seen": round(s, 4), "rows_with_a_part_unseen": rows, "unseen_chars_by_part": dict(parts)}
                bad |= s < a.need; print(f, "%.1f%%" % (100 * s), "| rows with a part unseen: %d" % len(rows), dict(parts.most_common(6)) if s < a.need else "")
    if a.json: open(a.json, "xb").write((json.dumps(rep, indent=1, ensure_ascii=False) + "\n").encode("utf-8"))
    sys.exit(1 if bad else 0)
