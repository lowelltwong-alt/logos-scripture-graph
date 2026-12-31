"""Before a confirm reader starts: does anything it sees before its own division give a break of ours away? Refuses (exit 2) if a text file marks verses as context, names rows, or begins or ends a passage at an edge of our rows, as they are now or were before; if the brief or the message gives a number of rows or changes, or a range that begins or ends at a break the reader has yet to find; or if the rows of one part give away a break in the text of a later part.
With --small-letters it also refuses a capital in the lines "RP: " and "SBL: ", because an edition's capitals can follow its own paragraphs.
usage: check_not_shown.py --rows NOW --before BEFORE --verses Matt_rp.txt --packet DIR [--todo todo_C5.json] [--brief F --message F]"""
import argparse, json, re, sys
from pathlib import Path
ap = argparse.ArgumentParser(); [ap.add_argument("--" + k, required=k in ("rows", "before", "verses", "packet"), default="todo.json" if k == "todo" else None) for k in ("rows", "before", "verses", "packet", "todo", "brief", "message")]
ap.add_argument("--small-letters", action="store_true"); a = ap.parse_args(); rd = lambda p: Path(p).read_text(encoding="utf-8"); V = [tuple(map(int, l.split("\t")[0].split(".")[1:])) for l in rd(a.verses).split("\n") if re.match(r"Matt\.\d+\.\d+\t", l)]; ix = {v: i for i, v in enumerate(V)}; s = lambda i: "%d:%d" % V[i]  # noqa: E731
first = lambda p: {ix[tuple(map(int, re.findall(r"\.(\d+)\.(\d+)", json.loads(l)["span"])[0]))] for l in rd(p).split("\n") if l}  # noqa: E731
now = first(a.rows); EDGE = now | first(a.before); E = []
RNG = [(re.compile(r"Matt\.(\d+)\.(\d+)-(?:Matt\.)?(\d+)\.(\d+)"), 4), (re.compile(r"(?<![\d:.])(\d+):(\d+)\s*[-–]\s*(\d+):(\d+)"), 4), (re.compile(r"(?<![\d:.])(\d+):(\d+)[-–](\d+)(?![\d:])"), 3), (re.compile(r"(?<![\d:.])(\d+):(\d+)/(\d+):(\d+)"), 0)]
def ranges(t):
    o = set()
    for rx, n in RNG:
        for m in rx.finditer(t):
            g = list(map(int, m.groups())); x = (g[0], g[1]); y = (g[2], g[3]) if n != 3 else (g[0], g[2])
            if x in ix and y in ix and ix[x] <= ix[y]: o |= {ix[y]} if n == 0 else {ix[x], ix[y] + 1}
    return o
T = json.loads(rd(Path(a.packet) / a.todo)); inner = {}; nb = 0
for p in T["parts"]:
    t = rd(Path(a.packet) / p["files"][0]); H = [ix[tuple(map(int, m.groups()))] for m in re.finditer(r"^## (\d+):(\d+)$", t, re.M)]
    if len(H) != len(re.findall(r"^## ", t, re.M)): E.append("part %d: a heading is not a bare verse" % p["part"])
    if re.search(r"\(context\)|M8-Matt-|\brows?\b(?!: Matt)", t.split("\n## ", 1)[0] + "\n".join(l for l in t.split("\n") if not re.match(r"(RP|SBL|WEB): ", l)), re.I): E.append("part %d: the text file names rows or context" % p["part"])
    if a.small_letters and re.search(r"^(RP|SBL): .*", t, re.M) and any(c.isupper() or c.istitle() for m in re.finditer(r"^(?:RP|SBL): (.*)$", t, re.M) if not m[1].startswith("(this edition") for c in m[1]): E.append("part %d: a Greek text has capital letters" % p["part"])
    if "may begin or end in the middle of a unit" not in t: E.append("part %d: the text file does not say that a passage may begin or end in the middle of a unit" % p["part"])
    for i, v in enumerate(H):
        if i == 0 or H[i - 1] != v - 1:
            if v in EDGE and v: E.append("part %d: a passage begins at %s, an edge of ours" % (p["part"], s(v)))
            if i and H[i - 1] + 1 in EDGE: E.append("part %d: a passage ends at %s, an edge of ours" % (p["part"], s(H[i - 1])))
    if H[-1] + 1 in EDGE: E.append("part %d: a passage ends at %s, an edge of ours" % (p["part"], s(H[-1])))
    inner[p["part"]] = {v for v in H if v - 1 in set(H)} & now; nb += len(inner[p["part"]])
P = [p["part"] for p in T["parts"]]
for i, p in enumerate(T["parts"]):
    r = ranges(rd(Path(a.packet) / p["files"][1]))
    for q in P[i + 1:]:
        x = r & inner[q]
        if x: E.append("the rows of part %d give away %s in the text of part %d" % (p["part"], ", ".join(map(s, sorted(x))), q))
for n in ("brief", "message"):
    f = getattr(a, n)
    if not f: continue
    t = rd(f); x = ranges(t) & set().union(*inner.values())
    if x: E.append("the %s gives away %s" % (n, ", ".join(map(s, sorted(x)))))
    N = {ix[v] for v in (tuple(map(int, m.groups())) for m in re.finditer(r"(?<![\d:.-])(\d+):(\d+)(?![\d:])", t)) if v in ix}; B_ = set().union(*inner.values()); x = {v for v in N if v in B_ or v + 1 in B_}
    if x: E.append("the %s names %s, the first or last verse of a row in the reader's text" % (n, ", ".join(map(s, sorted(x)))))
    m = re.findall(r"[^\n]{0,30}\b\d+ (?:asked |changed )?(?:rows|changes|items)\b[^\n]{0,20}", t)
    if m: E.append("the %s gives a number of rows or changes: %r" % (n, m[:3]))
print(json.dumps({"status": "REFUSED" if E else "PASS", "parts": len(P), "breaks_to_find": nb, "errors": E[:20], "count": len(E)}, ensure_ascii=False)); sys.exit(2 if E else 0)
