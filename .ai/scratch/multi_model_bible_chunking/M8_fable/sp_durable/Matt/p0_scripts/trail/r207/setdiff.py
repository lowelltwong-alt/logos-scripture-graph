"""Final (b8) breaks not in the first draft, and first-draft breaks not final. usage (from SP): setdiff.py"""
import json, re
from pathlib import Path
V = [tuple(map(int, l.split("\t")[0].split(".")[1:])) for l in Path("Matt/Matt_rp.txt").read_text(encoding="utf-8").split("\n") if l.startswith("Matt.")]; ix = {v: i for i, v in enumerate(V)}
def br(f):
    R = [json.loads(l) for l in Path(f).read_text(encoding="utf-8").split("\n") if l]
    return {"%d:%d/%d:%d" % (V[ix[a] - 1] + a) for a in (tuple(map(int, re.search(r"Matt\.(\d+)\.(\d+)", r["span"]).groups())) for r in R[1:])}
a, b = br("Matt/review/r1/reviewed_rows.jsonl"), br("Matt/review/r1/rows_fixed.b8.jsonl"); print("final not first-draft:", sorted(b - a)); print("first-draft not final:", sorted(a - b)); print(len(a), len(b))
