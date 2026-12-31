"""Which verses of Matthew open, in the World English Bible, with an opening quotation mark although the speech before it has not been closed
(the mark repeated at a new paragraph inside a speech), and how many of our passages begin there? The rule is the one of p0_scripts/shown/quo.py;
this script also counts the final rows and writes the lists down. usage, from SP: count_web_marks_matt.py OUT.json   (OUT is create-only)"""
import hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, "Matt/tools"); import matt_lib                                      # noqa: E402
W = {v: " ".join(t.split()) for v, t in matt_lib.load_witnesses()["web"].items()}; assert len(W) == 1071, len(W)
op, rep = 0, set()
for v in sorted(W):
    t = W[v].strip()
    if t[:1] == "“" and op: rep.add(v)
    for c in t:
        if c == "“": op = 1
        elif c == "”": op = 0
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()                       # noqa: E731
F = {"first": "Matt/review/r1/reviewed_rows.jsonl", "final": "Matt/review/r1/rows_fixed.b10.jsonl"}
st = {n: {tuple(map(int, re.findall(r"\.(\d+)\.(\d+)", json.loads(x)["span"])[0])) for x in Path(p).read_text(encoding="utf-8").split("\n") if x.strip()} for n, p in F.items()}
M = {}
for n, d in (("blind Sonnet reader", ("RS/S1", "RS/S2", "RS/S3")), ("blind Fable reader", ("RF/F1", "RF/F2", "RF/F3"))):
    M[n] = {tuple(map(int, x.split("/")[1].split(":"))) for q in d for p in (Path("Matt/decision_trail/readers") / q).glob("S[0-9][0-9].json") for x in json.loads(p.read_text(encoding="utf-8"))["seams"]}
name = lambda S: ["%d:%d" % v for v in sorted(S)]                                      # noqa: E731
O = {"schema": "m8_matt_web_marks.v1", "book": "Matt", "text": "Matt/Matt_web_clean.txt, through Matt/tools/matt_lib.py", "verses": len(W),
     "rule": "a verse opens with a double opening mark while the last double mark before it was an opening one",
     "repeated_mark_at_the_opening": name(rep)}
for n, p in F.items():
    here = rep & st[n]
    O[n + "_passages"] = {"rows": p, "rows_sha256": sha(p), "passages": len(st[n]), "begin_at_a_repeated_mark": len(here), "where": name(here),
                          "readers": {r: {"drew_there": "%d of %d" % (len(m & here), len(here)), "drew_at_such_a_mark_where_we_have_no_break": "%d of %d" % (len(m & (rep - st[n])), len(rep - st[n]))} for r, m in M.items()}}
O["another_count"] = "The coordinating session counted 94 such verses with a rule that also counts a quotation inside a speech (sbl_capitals/web_marks.py, 2026-12-21); 50 of our first 207 passages begin there by both counts."
with open(sys.argv[1], "xb") as f: f.write((json.dumps(O, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(len(rep), {n: (O[n + "_passages"]["begin_at_a_repeated_mark"], O[n + "_passages"]["passages"], O[n + "_passages"]["readers"]) for n in F})
