"""WEB repeats the opening quotation mark at a new paragraph inside a speech that is still open. How many verses begin so, and do our breaks and the readers' marks stand there? usage: quo.py SP"""
import json, re, sys
from pathlib import Path
sys.argv = [sys.argv[0], sys.argv[1], "x", "y"]; B = Path(sys.argv[1]) / "Matt"; W = {}
sys.path.insert(0, str(B / "tools")); import matt_lib; W = {v: " ".join(t.split()) for v, t in matt_lib.load_witnesses()["web"].items()}
assert len(W) == 1071, len(W); op, re_ = 0, set()
for v in sorted(W):
    t = W[v].strip()
    if t[:1] == "“" and op: re_.add(v)
    for c in t:
        if c == "“": op = 1
        elif c == "”": op = 0
k = lambda s: tuple(map(int, s.split(":"))); st = lambda n: {tuple(map(int, re.findall(r"\.(\d+)\.(\d+)", json.loads(l)["span"])[0])) for l in (B / "review/r1" / n).read_text(encoding="utf-8").split("\n") if l}
M = {}
for n, d in (("Sonnet", ("RS/S1", "RS/S2", "RS/S3")), ("Fable", ("RF/F1", "RF/F2", "RF/F3"))): M[n] = {k(x.split("/")[1]) for q in d for p in (B / "decision_trail/readers" / q).glob("S[0-9][0-9].json") for x in json.loads(p.read_text(encoding="utf-8"))["seams"]}
S = st("reviewed_rows.jsonl"); print(len(re_), "verses reopen the quotation inside a speech;", len(re_ & S), "of them begin one of our 207 passages;", {n: "%d of %d there; %d of %d where we have no break" % (len(m & re_ & S), len(re_ & S), len(m & (re_ - S)), len(re_ - S)) for n, m in M.items()})
print("first ten:", ["%d:%d" % v for v in sorted(re_)][:10]); print("the one-verse check:", W[(23, 13)][:60], "|", W[(23, 14)][:60], "|", W[(5, 13)][:40], "|", W[(5, 14)][:40])
