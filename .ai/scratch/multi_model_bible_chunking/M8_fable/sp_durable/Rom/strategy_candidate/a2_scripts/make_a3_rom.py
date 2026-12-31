"""Romans strategy a3 (orchestrator reconcile of toolkit review K1 D1-D3; claude-opus-5-5, grader_fallback OW-25).
From the ACCEPTED a2 copies (Rom/book_strategy_Rom.md, Rom/strategy_plan_Rom.json):
  K1-D2: every plan scrutiny disposition becomes the md's full text: the md line that starts with the plan's (possibly
         truncated) text, up to its end; a disposition that is no prefix of any md line is reported, never guessed.
  K1-D3: the plan's 5:12/5:13-17 sentence is mirrored from the md (C2 D4 corrected only the md in a2).
  K1-D1: the lens reason names 7:25 as a thanksgiving-formula difference, not a connective-level one (md and plan).
Asserts after the edits: every plan disposition is a substring of the md. Writes a3 to OUTDIR (create-only).
usage: make_a3_rom.py OUTDIR
"""
import hashlib, json, sys
from pathlib import Path

ROM = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom")
OUT = Path(sys.argv[1])
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
mdb, pb = (ROM / "book_strategy_Rom.md").read_bytes(), (ROM / "strategy_plan_Rom.json").read_bytes()
assert sha(mdb).startswith("0d1135d6a849") and sha(pb).startswith("152496e0924e")
md, plan = mdb.decode("utf-8"), json.loads(pb)
log = []

# K1-D1 (md and plan)
O1 = "connective-level differences at or near seams (2:17, 3:28, 7:25, 12:20)"
N1 = ("connective-level differences at or near seams (2:17, 3:28, 12:20), a thanksgiving-formula difference at 7:25 "
      "(RP eucharisto, SBLGNT charis)")
assert md.count(O1) == 1, md.count(O1)
md = md.replace(O1, N1)
lr = plan["lens"]["reason"]
assert lr.count(O1) == 1
plan["lens"]["reason"] = lr.replace(O1, N1)
log.append({"defect": "K1-D1", "md": 1, "plan": 1})

# K1-D3 (plan mirrors md)
O3 = "and 5:13-17 is a parenthesis whose row extent the writer weighs"
N3 = ("and the writer weighs whether a parenthesis runs 5:13-14 or 5:13-17 (the comparison wording returns at 5:15 and "
      "again at 5:18 with ara oun); the md decides neither")
assert md.count(N3) == 1, "md must already carry the C2 D4 text"
n = [0]


def fix3(o):
    if isinstance(o, dict):
        return {k: fix3(v) for k, v in o.items()}
    if isinstance(o, list):
        return [fix3(v) for v in o]
    if isinstance(o, str) and O3 in o:
        n[0] += o.count(O3)
        return o.replace(O3, N3)
    return o


plan = fix3(plan)
assert n[0] == 1, n[0]
log.append({"defect": "K1-D3", "plan": 1})

# K1-D2 (plan dispositions from md lines)
lines = md.split("\n")
fixed, unresolved = [], []
for i, t in enumerate(plan["scrutiny_targets"]):
    d = t["disposition"]
    if d in md and any(l.endswith(d) or l.rstrip().endswith(d) for l in lines if d in l):
        continue  # already whole: the disposition ends where its md line ends
    hits = [l for l in lines if d in l]
    if len(hits) != 1:
        unresolved.append({"i": i, "target": t["target"][:60], "len": len(d), "md_lines_containing": len(hits)})
        continue
    l = hits[0]
    full = l[l.index(d):].rstrip()
    assert full.startswith(d) and len(full) >= len(d)
    t["disposition"] = full
    fixed.append({"i": i, "from": len(d), "to": len(full)})
log.append({"defect": "K1-D2", "fixed": fixed, "unresolved": unresolved})
assert all(t["disposition"] in md for t in plan["scrutiny_targets"])

OUT.mkdir(parents=True, exist_ok=False)
nm = md.encode("utf-8")
npb = (json.dumps(plan, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
for name, b in (("book_strategy_Rom.a3.md", nm), ("strategy_plan_Rom.a3.json", npb)):
    assert b.count(b"\r") == 0
    with open(OUT / name, "xb") as fh:
        fh.write(b)
print(json.dumps({"log": log, "md": sha(nm)[:12], "plan": sha(npb)[:12]}))
