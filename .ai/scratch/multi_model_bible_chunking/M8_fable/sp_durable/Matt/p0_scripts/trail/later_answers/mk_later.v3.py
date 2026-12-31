"""Trial forms of the later answers for the end-review questions that the fix round overtook (R275). Writes only to the folder named.
Two changes a line: status, and one new field later_answer (R279). A question named after OUTDIR stays open, because the reader found it only partly answered.
usage from SP/Matt: mk_later.py SORT.json OUTDIR [ID that stays open ...]"""
import json, sys, re
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
SORT, OUT = sys.argv[1], Path(sys.argv[2])
rd = lambda f: [json.loads(x) for x in open(f, encoding="utf-8") if x.strip()]
rows = rd("review/r1/rows_fixed.b9.jsonl")
sha = "81f2ed543dfd96af53d7bc9eac4c9ac94042a6c36d690a2d64a85dec12e25353"
import hashlib; assert hashlib.sha256(Path("review/r1/rows_fixed.b9.jsonl").read_bytes()).hexdigest() == sha
pt = lambda s: tuple(map(int, s.split(":")))
span = lambda r: tuple(tuple(map(int, x.split(".")[1:])) for x in r["span"].split("-"))
def holds(v):
    r = [r for r in rows if span(r)[0] <= pt(v) <= span(r)[1]]; assert len(r) == 1; return r[0]
def name(r):
    (a, b), (c, d) = span(r); return f"{a}:{b}-{d}" if a == c and b != d else f"{a}:{b}" if (a, b) == (c, d) else f"{a}:{b}-{c}:{d}"
S = {i["id"]: i for i in json.load(open(SORT, encoding="utf-8"))["items"] if i["sort"] == "overtaken"}; STAY = set(sys.argv[3:]); assert STAY <= set(S); S = {k: v for k, v in S.items() if k not in STAY}
SRC = "fable_end_review/routed_items.addendum_3.jsonl"
src = rd(SRC); lines = [x for x in open(SRC, encoding="utf-8", newline="").read().split("\n")]
outB, show = [], []
AND = lambda xs: xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
for ln in lines:
    if not ln.strip(): outB.append(ln); continue
    d = json.loads(ln)
    assert json.dumps(d, ensure_ascii=False) == ln, d["id"]          # the file's own form, so an untouched line stays byte for byte
    if d["id"] not in S: outB.append(ln); continue
    s = S[d["id"]]; g, m = s["breaks_removed"], s["breaks_made"]
    now = []
    for b in g + m:
        for v in b.split("/"):
            t = name(holds(v)); t in now or now.append(t)
    now.sort(key=lambda t: pt(t.split("-")[0]))
    st = AND([f"{f['from']} (item {f['n']} of the joined fix list)" for f in s["fix_steps"]])
    done = AND(([f"removed the break{chr(115)*(len(g)>1)} at {AND(g)}"] if g else []) + ([f"made the break at {AND(m)}"] if m else []))
    text = f"The fix round has already {done}: {st}. " + (f"The verses named now stand in {now[0]}." if len(now) == 1 else f"The passages there are now {AND(now)}.") + (" " + s["what_is_left_or_why"] if s["what_is_left_or_why"] else "")
    add = {"later_answer": text + f" Rows in force: review/r1/rows_fixed.b9.jsonl sha256 {sha}. Written by the parent chat of this book, by script (R275, R279)."}
    b = dict(d); b["status"] = "settled_in_the_fix_pass"; b.update(add); outB.append(json.dumps(b, ensure_ascii=False))
    assert {k: v for k, v in b.items() if k not in add and k != "status"} == {k: v for k, v in d.items() if k != "status"}
    show.append((d["id"], d["order"], add["later_answer"]))
assert len(show) == 14 - len(STAY) and sum(a != b for a, b in zip(lines, outB)) == len(show) and len(lines) == len(outB)
OUT.mkdir(exist_ok=True)
(OUT / "routed_items.addendum_3.jsonl").write_text("\n".join(outB), encoding="utf-8", newline="\n")
with open(OUT / "side_by_side.md", "w", encoding="utf-8", newline="\n") as f:
    for i, o, t in show: f.write(f"## {i}\n- the question's own words (unchanged): {o}\n- status: open -> settled_in_the_fix_pass\n- later answer (new): {t}\n\n")
print(len(show), "written")
