"""Reading packets for the make-up ruling on part W4 (and the three W2 passages): every text of the rows, and every text of the reviewers' files, passage by
passage, so that it can be read whole and the reading can be measured. Writes P*.md and packets.json here; checks that nothing of the sources is missing."""
import hashlib, json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"; LN = ("L1", "L1F", "L2", "L2O"); LIM = 37500
sha = lambda b: hashlib.sha256(b).hexdigest(); jl = lambda p: [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
SRC = {}
def load(rel, f): b = (R / rel).read_bytes(); SRC["Rev/" + rel] = sha(b); return f(R / rel)
def show(o, ind=0):
    """a value as plain lines: every text whole, on its own line"""
    pad = "  " * ind
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, (dict, list)) and v: yield "%s%s:" % (pad, k); yield from show(v, ind + 1)
            else: yield "%s%s: %s" % (pad, k, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))
    elif isinstance(o, list):
        for i, v in enumerate(o):
            if isinstance(v, (dict, list)): yield "%s- (%d)" % (pad, i + 1); yield from show(v, ind + 1)
            else: yield "%s- %s" % (pad, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False))
    else: yield pad + str(o)
def wrap(line, n=1200):
    """cut a long line at spaces: the reading tool shows only the first 2,000 characters of a line"""
    pad = re.match(r" *", line)[0]
    while len(line) > n:
        i = line.rfind(" ", len(pad) + 1, n); assert i > len(pad); yield line[:i]; line = pad + line[i + 1:]
    yield line
def leaves(o):
    if isinstance(o, dict):
        for v in o.values(): yield from leaves(v)
    elif isinstance(o, list):
        for v in o: yield from leaves(v)
    elif isinstance(o, str): yield o
rowsof = {P: load("writer_landed/%s/%s_rows.jsonl" % (P, P), jl) for P in ("W4", "W2")}
lens = {(l, P): load("review/landed/lens_%s_%s.json" % (l, P), lambda p: json.loads(p.read_text(encoding="utf-8"))) for P in ("W4", "W2") for l in LN}
T2 = ("W2-003", "W2-006", "W2-007"); need = []; units = []
for P, ids in (("W4", [r["decision_id"] for r in rowsof["W4"]]), ("W2", T2)):
    for i in ids:
        r = next(x for x in rowsof[P] if x["decision_id"] == i); sec = [("THE PASSAGE'S ROW, every field", list(show(r)))]; need += list(leaves(r))
        for l in LN:
            f = [x for x in lens[(l, P)]["findings"] if x["row_id"] == i]; c = [x for x in lens[(l, P)]["rows_checked"] if x["row_id"] == i]; assert len(c) == 1, (l, i, len(c)); need += [t for x in f + c for t in leaves(x)]
            sec.append(("FINDINGS of %s on this row: %d" % (l, len(f)), [z for x in f for z in list(show(x)) + [""]]))
        for l in LN: sec.append(("STEP NOTES of %s on this row" % l, list(show(next(x for x in lens[(l, P)]["rows_checked"] if x["row_id"] == i)))))
        units.append(("%s, %s" % (i, r["span"]), sec))
assert sum(len(lens[(l, "W4")]["findings"]) for l in LN) == 50 and all(any(f["row_id"] == r["decision_id"] for r in rowsof["W4"]) for l in LN for f in lens[(l, "W4")]["findings"])
rest = []
for l in LN:
    o = {k: v for k, v in lens[(l, "W4")].items() if k not in ("findings", "rows_checked")}; need += list(leaves(o)); rest.append(("THE REST OF %s's FILE on part W4" % l, list(show(o))))
units.append(("W4 as a whole: the rest of the four reviewers' files", rest))
P = []
for name, sec in units:
    cur, n, k = ["# " + name], 0, 1; out = []
    for head, L in sec:
        for line in [w for x in ["", "## " + head] + L for w in wrap(x)]:
            if n + len(line) > LIM and n: out.append(cur); cur, n = ["# %s, continued" % name, "", "## %s (continued)" % head], 0
            cur.append(line); n += len(line) + 1
    out.append(cur); tag = re.match(r"W\d+(-\d+)?", name)[0].replace("-", "_")
    for z, c in enumerate(out): P.append(("P_%s%s.md" % (tag + ("_rest" if "whole" in name else ""), "" if len(out) == 1 else "_%d" % (z + 1)), "\n".join(c) + "\n", name))
sq = lambda s: re.sub(r"\s+", " ", s).strip()
allt = sq("\n".join(t for _, t, _ in P)); miss = [t for t in need if sq(t) and sq(t) not in allt]; assert max(len(x) for _, t, _ in P for x in t.split("\n")) <= 1200
print(len(P), "packets", sum(len(t) for _, t, _ in P), "characters; largest", max(len(t) for _, t, _ in P), "| texts required", len(need), "missing", len(miss)); assert not miss, miss[:2]
for n, t, _ in P: Path(n).write_text(t, encoding="utf-8", newline="\n")
Path("packets.json").write_text(json.dumps({"made_by": "mk_packets.py", "sources": SRC, "packets": [{"file": n, "covers": c, "chars": len(t), "sha256": sha(t.encode("utf-8"))} for n, t, c in P]}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
for n, t, c in P: print("%-18s %6d  %s" % (n, len(t), c))
