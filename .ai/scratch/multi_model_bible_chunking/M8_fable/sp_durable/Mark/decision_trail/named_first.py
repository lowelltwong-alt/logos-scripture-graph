"""Which of our breaks had each blind reader of Mark seen named before it divided that part of the text? Measured on the run's own record: its messages and every tool result up to the moment it saved its division of the part.
named: written as a break (5:43/6:1). edge: the start or end of a verse range (6:1-6:30). verse: only the number of the verse where a passage of ours opens. The verse numbers of the text pages themselves are not counted.
usage, from sp_durable: named_first.py TRANSCRIPT_DIR OUT.json   (the way of Hebrews' breaks_shown_first.py, part by part)"""
import json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, str(Path(__file__).resolve().parent)); import first_marks as M
T, OUT = Path(sys.argv[1]), Path(sys.argv[2]); B = M.B; c, t = M.c, M.t; rd = lambda p: (B / p).read_text(encoding="utf-8")  # noqa: E731
V = [l.split("\t")[0][5:].replace(".", ":") for l in rd("Mark_rp.txt").split("\n") if l.startswith("Mark.")]; at = {v: i for i, v in enumerate(V)}; nm = lambda i: "%s/%s" % (V[i - 1], V[i])  # noqa: E731
OUR = [t(c(a["span"].split("-")[1])) + "/" + t(c(b["span"].split("-")[0])) for a, b in zip(M.R, M.R[1:])]; assert all(nm(at[x.split("/")[1]]) == x for x in OUR)
sq = lambda s: re.sub(r"[\s\\\"|`*]+", "", s); plan = rd("book_strategy_Mark.md").split("\n"); H = [i for i, l in enumerate(plan) if l.startswith("## ")] + [len(plan)]; SEC = {}  # noqa: E731
for a, b in zip([0] + H, H): SEC["plan " + (plan[a].split()[1] if plan[a].startswith("## §") else "head or end")] = SEC.get("plan " + (plan[a].split()[1] if plan[a].startswith("## §") else "head or end"), "") + sq("\n".join(plan[a:b]))
RANGE = re.compile(r"(?<![\d:.])(?:Mark\.)?(\d{1,2})[:.](\d{1,2})\s?[-–]\s?(?:(?:Mark\.)?(\d{1,2})[:.])?(\d{1,2})(?![\d:.]\d|\d)"); SEAM = re.compile(r"(?<![\d:.])(\d{1,2}:\d{1,2})/(\d{1,2}:\d{1,2})(?!\d)"); POINT = re.compile(r"(?<![\d:.\-–/])(\d{1,2}:\d{1,2})(?![\d:]|[-–/]\d)")
P = json.loads(rd("review/r1/packets/packets.json")); P = P if isinstance(P, list) else P["packets"]; part_f = lambda v: next(i for i, p in enumerate(P, 1) if at[p["range"].split("-")[0]] <= at[v] <= at[p["range"].split("-")[1]])  # noqa: E731
W = {}
for i in range(1, 15):
    for v in re.findall(r"^## (\d+:\d+)$", rd("review/r1/confirm_packet/P%02d_text.md" % i), re.M): W.setdefault(v, i)
C = {k: {s for d in M.load("review/r1/reader_%s/S*.json" % k) for s in d["seams"]} for k in "FS"}; C["C"] = {t(c(x["after"])) + "/" + t(c(x["before"])) for d in M.load("review/r1/confirm_C*_out/D*.json") for x in d["edges"]}


def run(agent, brief, names, part):
    papers = {**SEC, "its brief": sq(rd("review/" + brief))}; steps = []; saved = {}
    for l in (T / "subagents" / ("agent-%s.jsonl" % agent)).open(encoding="utf-8"):
        d = json.loads(l); x = (d.get("message") or {}).get("content"); ts = d.get("timestamp") or ""
        for b in [{"type": "text", "text": x}] if isinstance(x, str) else x or []:
            if b.get("type") == "tool_use" and d.get("type") == "assistant":
                s = json.dumps(b.get("input"), ensure_ascii=False)
                for n in re.findall(names, s):
                    if re.search(r"seams|edges", s): saved.setdefault(int(n), ts)
            if d.get("type") == "user":
                q = b.get("text") if b.get("type") == "text" else b.get("content") if b.get("type") == "tool_result" else ""; q = q if isinstance(q, str) else "\n".join(y.get("text", "") for y in q or [] if isinstance(y, dict)); steps.append((ts, re.sub(r"^\s*\d+[\t→]", "", q, flags=re.M)))
    got = {}   # break -> [(time, kind, paper)]

    def where(s, m):
        for n in (14, 7):
            k = sq(s[max(0, m.start() - n):m.end() + n]); f = [f for f, y in papers.items() if k in y]
            if f: return f
        return []
    for ts, s in steps:
        def put(i, kind, m):
            w = where(s, m)
            if kind != "verse" or w: got.setdefault(nm(i), []).append((ts, kind, tuple(w) or ("rows of an earlier part, or another paper",)))
        for m in RANGE.finditer(s):
            a, b = "%s:%s" % m.group(1, 2), "%s:%s" % (m.group(3) or m.group(1), m.group(4))
            if a in at and b in at and at[a] < at[b]:
                if at[a]: put(at[a], "edge", m)
                if at[b] + 1 < len(V): put(at[b] + 1, "edge", m)
        for m in SEAM.finditer(s):
            if m.group(2) in at and at[m.group(2)] and V[at[m.group(2)] - 1] == m.group(1): put(at[m.group(2)], "named", m)
        for m in POINT.finditer(s):
            if at.get(m.group(1)): put(at[m.group(1)], "verse", m)
    o = {}
    for b in OUR:
        n = part(b)
        if n is None or n not in saved: continue
        g = [x for x in got.get(b, []) if x[0] < saved[n]]; pl = [x for x in g if x[2][0].startswith("plan")]; k = lambda z: next((q for q in ("named", "edge", "verse") if q in {x[1] for x in z}), None)  # noqa: E731
        o[b] = {"part": n, "in_the_plan": k(pl), "anywhere": k(g), "where": sorted({f for x in g if x[1] == k(g) for f in x[2]})}
    return o, saved


if __name__ == "__main__":
    n1 = r"S(\d\d)\.json"; n2 = r"D(\d\d)\.json"; second = lambda b: part_f(b.split("/")[1])  # noqa: E731
    both = lambda b: (W[b.split("/")[1]] if b.split("/")[0] in W and b.split("/")[1] in W and W[b.split("/")[0]] == W[b.split("/")[1]] else None)  # noqa: E731
    R = {"F": run("a891d9f1765c4803a", "BRIEF_READER_F_e2.md", n1, second), "S": run("afd70ba18906246f4", "BRIEF_READER_S.md", n1, second), "C1": run("a12c119605cf056ab", "BRIEF_CONFIRM_C1.md", n2, both), "C2": run("a4e176e2036100727", "BRIEF_CONFIRM_C2.md", n2, both)}
    assert {x["part"] for x in R["F"][0].values()} == set(range(1, 12)), "a part holds no break"
    for k, (o, s) in R.items(): print(k, len(o), "breaks; parts saved", sorted(s), min(s.values()), {q: sum(x["in_the_plan"] == q for x in o.values()) for q in ("named", "edge", "verse", None)}, "anywhere", {q: sum(x["anywhere"] == q for x in o.values()) for q in ("named", "edge", "verse", None)})
    OUT.write_bytes((json.dumps({k: {"saved": {str(n): x for n, x in s.items()}, "breaks": o} for k, (o, s) in R.items()}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
