"""How much of each packet a Mark reader lane really had in front of it, measured from the harness record of the lane, not from what
the lane says (ruling R48). Mark's copy of Matt/review/read_coverage.py (3afe53fc0650...), with four additions:
  - Mark's packets and row headings ("## W1-001  Mark 1:1-1:3");
  - `before_verdict`: the share shown before the lane's first tool call that names that packet's verdict file (Rnn.json);
  - `by_text` and `share_shown`: one share for the rows and one for each of RP, SBLGNT and the WEB, each held to --need;
  - `unique`: the share over pieces that stand in one packet file only, because a piece repeated elsewhere may have been shown there.
Every line is cut into pieces of 80 characters; a piece counts as seen if it stands in any tool result the lane got back. It shows what
was displayed, never whether it was weighed. Exit 1 if any packet file is under --need (default 0.99) on any of the three shares.
usage: read_coverage.py RECORD.jsonl --packets-dir DIR [--need 0.99] [--verdict R%02d.json] [--glob "P*.md"] [--json OUT]  |  --selftest
The confirm lane: --glob "CONFIRM_*.md" --verdict ANSWERS.json"""
import argparse, collections, hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
sq = lambda s: re.sub(r"\s+", " ", s).strip()  # noqa: E731


def stream(rec):
    """[(kind, text)] in record order: 'shown' for a tool result, 'call' for a tool call's input."""
    out = []
    for line in rec.split("\n"):
        try: r = json.loads(line)
        except ValueError: continue
        c = (r.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if not isinstance(b, dict): continue
            if b.get("type") == "tool_result":
                t = b.get("content"); out.append(("shown", sq(t if isinstance(t, str) else " ".join(x.get("text", "") for x in t or [] if isinstance(x, dict)))))
            elif b.get("type") == "tool_use": out.append(("call", json.dumps(b.get("input"), ensure_ascii=False)))
    return out


def pieces(line, n=80):
    s = sq(line); return [s[i:i + n] for i in range(0, len(s), n)] if len(s) >= 12 else []


def cover(text, seen, only=None):
    tot = got = 0; row, part = "head", ""; miss = collections.defaultdict(lambda: [0, 0])
    for line in text.split("\n"):
        m = re.match(r"## (W\d+-\d+|\S.*)", line)
        if m: row, part = m.group(1)[:24], ""
        h = re.match(r"\*\*([^*]+)\*\*", line)
        if h: part = h.group(1)[:28]
        for p in pieces(line):
            if only is not None and p not in only: continue
            tot += len(p); ok = p in seen; got += len(p) if ok else 0; k = miss[(row, part)]; k[0] += len(p); k[1] += 0 if ok else len(p)
    return got / tot if tot else 1.0, {k: v for k, v in miss.items() if v[1]}


def measure(files, st, verdict):
    whole = "\n".join(t for k, t in st if k == "shown"); n = collections.Counter(p for t in files.values() for p in {q for l in t.split("\n") for q in pieces(l)}); one = {p for p, c in n.items() if c == 1}; rep = {}
    for f, text in sorted(files.items()):
        m = re.match(r"P(\d+)_", f); vf = verdict % int(m.group(1)) if "%" in verdict else verdict; cut = next((j for j, (k, t) in enumerate(st) if k == "call" and vf in t), None); early = "\n".join(t for k, t in st[:cut] if k == "shown") if cut is not None else whole
        s, m = cover(text, whole); u, _ = cover(text, whole, one); e, me = cover(text, early); by = collections.Counter()
        for (r, p), v in m.items(): by[p] += v[1]
        rep[f] = {"shown": round(s, 4), "unique": round(u, 4), "before_verdict": round(e, 4), "verdict_call_found": cut is not None,
                  "by_text": {n: round(cover("\n".join(l for l in text.split("\n") if l.startswith(n + ": ")), whole)[0], 4) for n in ("RP", "SBL", "WEB") if re.search("(?m)^%s: " % n, text)},
                  "rows_with_a_part_not_shown": sorted({r for r, _ in m}), "rows_not_fully_shown_before_the_verdict": sorted({r for r, _ in me}), "characters_not_shown_by_part": dict(by)}
    return rep


def selftest():
    fill = lambda k: " ".join("%s%04d" % (k, i) for i in range(120))  # noqa: E731
    F = {"P01_rows.md": "# x\n## W1-001  Mark 1:1-1:3\n**Why**\n%s\n**Evidence**\n%s\n" % (fill("a"), fill("b")), "P02_rows.md": "# y\n## W2-001  Mark 2:1-2:12\n**Why**\n%s\n%s\n" % (fill("c"), fill("a"))}
    res = lambda s: json.dumps({"message": {"content": [{"type": "tool_result", "content": [{"type": "text", "text": s}]}]}}); call = lambda s: json.dumps({"message": {"content": [{"type": "tool_use", "input": {"command": s}}]}})  # noqa: E731
    run = lambda *L: measure(F, stream("\n".join(L)), "R%02d.json"); T1, T2 = F["P01_rows.md"], F["P02_rows.md"]; ok = []  # noqa: E731
    V = {"P01_text.md": "## 1:1\nRP: %s\nSBL: %s\nWEB: %s\n" % (fill("r"), fill("s"), fill("e"))}; g = measure(V, stream(res(V["P01_text.md"].split("\nSBL")[0])), "R%02d.json")["P01_text.md"]["by_text"]; ok.append(("a text not shown", g["RP"] == 1 and g["SBL"] < .02 and g["WEB"] < .02))
    g = run(res(T1), call("w R01.json"), res(T2), call("w R02.json")); ok.append(("whole read", all(v["shown"] == v["unique"] == v["before_verdict"] == 1 and not v["rows_with_a_part_not_shown"] for v in g.values())))
    g = run(res(T1.split("**Evidence**")[0]), res(T2)); ok.append(("half of one file", .4 < g["P01_rows.md"]["shown"] < .7 and g["P01_rows.md"]["rows_with_a_part_not_shown"] == ["W1-001"]))
    g = run(call("w R01.json"), res(T1), res(T2)); ok.append(("verdict written before reading", g["P01_rows.md"]["shown"] == 1 and g["P01_rows.md"]["before_verdict"] == 0 and g["P01_rows.md"]["rows_not_fully_shown_before_the_verdict"] == ["W1-001", "head"][:len(g["P01_rows.md"]["rows_not_fully_shown_before_the_verdict"])]))
    g = run(res(T2)); ok.append(("text repeated in another file", g["P01_rows.md"]["shown"] > .3 and g["P01_rows.md"]["unique"] < .05))
    g = run(json.dumps({"message": {"content": [{"type": "text", "text": T1 + T2}]}})); ok.append(("the lane's own words do not count", all(v["shown"] == 0 for v in g.values())))
    g = run(res("\n".join("%6d\t%s" % (i, l) for i, l in enumerate(T1.split("\n")))), res(T2)); ok.append(("numbered lines", g["P01_rows.md"]["shown"] == 1))
    g = measure({"CONFIRM_rows.md": T1}, stream("\n".join((res(T1), call("w ANSWERS.json")))), "ANSWERS.json"); ok.append(("a confirm packet", g["CONFIRM_rows.md"]["before_verdict"] == 1 and g["CONFIRM_rows.md"]["verdict_call_found"]))
    bad = [n for n, x in ok if not x]; print(json.dumps({"selftest": "FAIL" if bad else "PASS", "cases": len(ok), "fails": bad})); return 1 if bad else 0


if __name__ == "__main__":
    if "--selftest" in sys.argv: sys.exit(selftest())
    ap = argparse.ArgumentParser(); ap.add_argument("record"); ap.add_argument("--packets-dir", required=True); ap.add_argument("--need", type=float, default=.99); ap.add_argument("--verdict", default="R%02d.json"); ap.add_argument("--glob", default="P*.md"); ap.add_argument("--json"); a = ap.parse_args()
    raw = Path(a.record).read_bytes(); files = {p.name: p.read_text(encoding="utf-8") for p in Path(a.packets_dir).glob(a.glob)}
    if not files: sys.exit("REFUSED: no packets")
    rep = measure(files, stream(raw.decode("utf-8")), a.verdict); low = [f for f, v in rep.items() if min([v["shown"], v["unique"], v["before_verdict"]] + list(v["by_text"].values())) < a.need or not v["verdict_call_found"]]
    tot = {}
    for n in ("RP", "SBL", "WEB", "rows"):
        X = [(f, "\n".join(l for l in t.split("\n") if l.startswith(n + ": "))) for f, t in files.items()] if n != "rows" else [(f, t) for f, t in files.items() if "text" not in f]
        z = [(sum(len(p) for l in t.split("\n") for p in pieces(l)), cover(t, "\n".join(s for k, s in stream(raw.decode("utf-8")) if k == "shown"))[0]) for _, t in X]; m = sum(c for c, _ in z); tot[n] = round(sum(c * s for c, s in z) / m, 4) if m else None
    for f, v in rep.items(): print(f, *("%s %.1f%%" % (k, 100 * v[k]) for k in ("shown", "unique", "before_verdict")), "" if v["verdict_call_found"] else "| no verdict call found", ("| rows: " + " ".join(v["rows_not_fully_shown_before_the_verdict"])[:200]) if f in low else "")
    out = {"schema": "m8_mark_read_coverage.v1", "record": Path(a.record).name, "record_sha256": hashlib.sha256(raw).hexdigest(), "need": a.need, "under_the_bar": low, "share_shown": tot, "files": rep}
    if a.json: open(a.json, "xb").write((json.dumps(out, indent=1, ensure_ascii=False) + "\n").encode("utf-8"))
    print(json.dumps({"verdict": "PART-READ" if low else "WHOLE", "share_shown": tot, "files": len(rep), "under_the_bar": len(low)})); sys.exit(1 if low else 0)
