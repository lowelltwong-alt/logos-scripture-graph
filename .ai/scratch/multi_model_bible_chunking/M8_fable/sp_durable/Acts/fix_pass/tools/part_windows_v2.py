"""v2 (the last file, Q_last.md with L.json, is judged too: give it as the part L), made by port_v5.py from part_windows.py sha256 71cf9c96c8036b63efcc70d637685a49d50a9fc7a3cb1e0e98fe5084736ea44b.
Which parts of a record-check reader's answers stand when its context was compacted (2026-12-29: claude-sonnet-5-6 readers are compacted near 165,000 tokens).
A part STANDS only if
  1. its reasons file came back whole and then, with no compaction between, its grade file was last written;
  2. none of its records file came back before that last write (lines that also stand in another part's files are not counted);
  3. its records file came back whole and then, with no compaction between, its answer file was last written;
  4. in each of those two windows that follows a compaction, the brief came back whole before the write (the brief's own recovery rule).
'Came back whole' = at least 99% of the file's characters, counted in lines that stand in the tool results of that window (pieces add up, a listing that only names
the file counts for nothing). Writes are the answer files' own modification times. Prints figures only; reads no reasoning text. Writes OUT.json (LF).
usage (from SP): part_windows.py REC.jsonl PACKET_DIR OUT_DIR PARTS(01,21,..) OUT.json BRIEF.md | part_windows.py --selftest"""
import json, re, sys
from datetime import datetime, timezone
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
P = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()  # noqa: E731
NUM = re.compile(r"^\s*\d+(?:\t|→|: ?)"); norm = lambda s: re.sub(r"\s+", " ", s).strip()  # noqa: E731
lines_of = lambda t: {norm(x) for l in t.split("\n") for x in (l, NUM.sub("", l)) if norm(x)}  # noqa: E731


def events(recs):
    """[(time, set of result lines)], [compaction times]"""
    res, comp, seen = [], [], set()
    for l in recs:
        d = json.loads(l); c = (d.get("message") or {}).get("content"); t = d.get("timestamp")
        if d.get("subtype") == "compact_boundary": comp.append(P(t))
        for b in c if isinstance(c, list) else []:
            if b.get("type") == "tool_result" and b["tool_use_id"] not in seen:
                seen.add(b["tool_use_id"]); r = b.get("content"); r = r if isinstance(r, str) else "\n".join(x.get("text", "") for x in r or [] if isinstance(x, dict)); res.append((P(t), lines_of(r)))
    return res, sorted(set(comp))


def judge(part, res, comp, text, mt, brief="BRIEF", elsewhere=frozenset()):
    seg = lambda x: sum(1 for c in comp if c < x)  # noqa: E731
    want = {f: {norm(l) for l in t.split("\n") if norm(l)} for f, t in text.items()}
    def share(f, upto, window=None):
        got = set().union(*([s & want[f] for t, s in res if t <= upto and (window is None or seg(t) == window)] or [set()])); return sum(map(len, got)) / max(1, sum(map(len, want[f])))
    others = set().union(*[w for f, w in want.items() if not f.endswith("records.md")]) if want else set()
    rs, rc = "Q%s_reasons.md" % part, "Q%s_records.md" % part; own = {l for l in want[rc] if len(l) >= 40} - others - elsewhere; g, e = mt.get("G" + part), mt.get("E" + part); why, m = [], {}
    if not g or not e: why.append("grade or answer file missing")
    else:
        m = {"reasons_in_the_grade_window": round(share(rs, g, seg(g)), 4), "records_in_the_answer_window": round(share(rc, e, seg(e)), 4), "records_seen_before_the_grade": round(sum(len(l) for l in set().union(*([s & own for t, s in res if t < g] or [set()]))) / max(1, sum(map(len, own))), 4)}
        if m["reasons_in_the_grade_window"] < 0.99: why.append("grade saved without the whole reasons file in the same window (%.0f%%)" % (100 * m["reasons_in_the_grade_window"]))
        if m["records_seen_before_the_grade"] > 0: why.append("records opened before the grade was last saved (%.0f%%)" % (100 * m["records_seen_before_the_grade"]))
        if m["records_in_the_answer_window"] < 0.99: why.append("answers saved without the whole records file in the same window (%.0f%%)" % (100 * m["records_in_the_answer_window"]))
        for name, t in (("grade", g), ("answers", e)):
            if seg(t) and share(brief, t, seg(t)) < 0.99: why.append("brief not read again whole after the compaction, before the %s were last saved" % name)
    return {"part": part, "stands": not why, "why": why, "measures": m, "grade_saved": g, "answers_saved": e, "windows": [seg(g) if g else None, seg(e) if e else None]}


def judge_last(res, comp, text, t):     # Q_last.md came back whole in the window in which L.json was last written, after the brief if that window follows a compaction
    seg = lambda x: sum(1 for c in comp if c < x); why = []  # noqa: E731
    def share(f):
        w = {norm(l) for l in text[f].split("\n") if norm(l)}; got = set().union(*([s & w for u, s in res if u <= t and seg(u) == seg(t)] or [set()])); return round(sum(map(len, got)) / max(1, sum(map(len, w))), 4)
    if not t: return {"part": "L", "stands": False, "why": ["L.json missing"], "measures": {}, "grade_saved": None, "answers_saved": None, "windows": [None, None]}
    m = {"last_file_in_the_answer_window": share("Q_last.md")}
    if m["last_file_in_the_answer_window"] < 0.99: why.append("L.json saved without the whole of Q_last.md in the same window (%.0f%%)" % (100 * m["last_file_in_the_answer_window"]))
    if seg(t) and share("BRIEF") < 0.99: why.append("brief not read again whole after the compaction, before L.json was last saved")
    return {"part": "L", "stands": not why, "why": why, "measures": m, "grade_saved": None, "answers_saved": t, "windows": [None, seg(t)]}


def selftest():
    L = lambda k, n=10: "\n".join("%s line %02d of this file, long enough to be told from any other line" % (k, i) for i in range(n))  # noqa: E731
    X = {"Q01_reasons.md": L("reasons"), "Q01_records.md": L("records"), "BRIEF": L("brief")}; rs, rc, br = X["Q01_reasons.md"], X["Q01_records.md"], X["BRIEF"]; num = lambda t: "\n".join("%d\t%s" % (i, l) for i, l in enumerate(t.split("\n"), 1))  # noqa: E731
    E = lambda *x: [(t, lines_of(s)) for t, s in x]; half = lambda t, a: "\n".join(t.split("\n")[a:a + 5]); ok = E((1, num(rs)), (3, num(rc))); m = {"G01": 2, "E01": 4}  # noqa: E731
    T = [("clean", ok, [], m, True), ("compacted after", ok, [5], m, True), ("before, no brief", ok, [0.5], m, False), ("before, brief in two pieces", ok + E((0.6, half(br, 0)), (0.7, half(br, 5))), [0.5], m, True),
         ("reasons|grade", ok, [1.5], m, False), ("grade|records, no brief", ok, [2.5], m, False), ("grade|records, brief reread", ok + E((2.7, br)), [2.5], m, True), ("brief reread too late", ok + E((4.5, br)), [2.5], m, False),
         ("records|answers", ok + E((3.7, br)), [3.5], m, False), ("listing only", E((1, "900 Q01_reasons.md"), (3, rc)), [], m, False), ("listing then read", E((0.5, "900 Q01_reasons.md\n900 Q01_records.md")) + ok, [], m, True),
         ("records first", E((1, rs), (1.5, half(rc, 0)), (3, rc)), [], m, False), ("no answers", ok, [], {"G01": 2}, False), ("shared line seen early", E((0.5, rc.split("\n")[0])) + ok, [], m, True, frozenset({norm(rc.split("\n")[0])})), ("same line, not shared", E((0.5, rc.split("\n")[0])) + ok, [], m, False), ("records in two pieces", E((1, rs), (2.5, half(rc, 0)), (3, half(rc, 5))), [], m, True),
         ("records, same piece twice", E((1, rs), (2.5, half(rc, 0)), (3, half(rc, 0))), [], m, False), ("two pieces, compacted between", E((1, rs), (2.5, half(rc, 0)), (2.8, br), (3, half(rc, 5))), [2.7], m, False)]
    bad = [x[0] for x in T if judge("01", x[1], x[2], X, x[3], elsewhere=x[5] if len(x) > 5 else frozenset())["stands"] != x[4]]; Y = {"Q_last.md": L("last"), "BRIEF": br}; q = Y["Q_last.md"]
    U = [("last clean", E((1, q)), [], 2, True), ("last, compacted between", E((1, q)), [1.5], 2, False), ("last, reread with the brief", E((1, q), (1.6, br), (1.7, q)), [1.5], 2, True), ("last, reread without the brief", E((1, q), (1.7, q)), [1.5], 2, False), ("last, half", E((1, half(q, 0))), [], 2, False), ("last missing", E((1, q)), [], None, False)]
    bad += [x[0] for x in U if judge_last(x[1], x[2], Y, x[3])["stands"] != x[4]]; print("selftest %d cases, wrong: %s" % (len(T) + len(U), bad or "none")); sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: selftest()
    rec, pk, od, parts, out, br = sys.argv[1:7]; res, comp = events(Path(rec).read_text(encoding="utf-8").splitlines()); J = []
    for p in parts.split(","):
        if p == "L":
            f = Path(od, "L.json"); J.append(judge_last(res, comp, {"Q_last.md": Path(pk, "Q_last.md").read_text(encoding="utf-8"), "BRIEF": Path(br).read_text(encoding="utf-8")}, f.stat().st_mtime if f.exists() else None)); continue
        text = {f: Path(pk, f).read_text(encoding="utf-8") for f in ("Q%s_reasons.md" % p, "Q%s_records.md" % p)}; text["BRIEF"] = Path(br).read_text(encoding="utf-8")
        other = {norm(l) for f in Path(pk).glob("*.md") if not f.name.startswith("Q%s_" % p) for l in f.read_text(encoding="utf-8").split("\n")}
        J.append(judge(p, res, comp, text, {k + p: Path(od, k + p + ".json").stat().st_mtime for k in "GE" if Path(od, k + p + ".json").exists()}, elsewhere=other))
    h = lambda x: datetime.fromtimestamp(x, timezone.utc).strftime("%H:%M:%S") if x else None  # noqa: E731
    with open(out, "w", encoding="utf-8", newline="\n") as fh: json.dump({"record": Path(rec).name, "compactions": comp, "parts": J}, fh, indent=1); fh.write("\n")
    print("compactions", [h(c) for c in comp])
    for j in J: print(j["part"], "STANDS" if j["stands"] else "SET ASIDE", "|", "; ".join(j["why"]) or "-", "| grade", h(j["grade_saved"]), "answers", h(j["answers_saved"]), "windows", j["windows"])
    sys.exit(0 if all(j["stands"] for j in J) else 1)
