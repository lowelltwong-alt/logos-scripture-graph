"""python adv_edge.py TRIAL.json WORKERS.jsonl OUTDIR   (from sp_durable) - rows_since_read alone, with the proposed rule: does it still refuse what it should? Changed copies go to OUTDIR only."""
import sys, json, hashlib
sys.dont_write_bytecode = True; sys.path.insert(0, "campaign/decision_index"); sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
import check_minimum_trail as C
m8 = Path("..").resolve(); out = Path(sys.argv[3]); test = json.load(open(sys.argv[1], encoding="utf-8")); runs = {}
for l in open(sys.argv[2], encoding="utf-8"):
    r = json.loads(l); runs[r.get("execution_id") or r.get("run")] = r
rows = [json.loads(l) for l in open("Matt/review/r1/rows_fixed.b8.jsonl", encoding="utf-8")]; old = C.EDGE_FIELD
def patched(on): C.EDGE_FIELD = type("Edge", (), {"search": staticmethod(lambda k: None if k == "boundary_rationale" else old.search(k))}) if on else old
def go(name, on, f=None):
    patched(on); rr = json.loads(json.dumps(rows))
    if f: f({x["decision_id"][-3:]: x for x in rr})
    p = out / ("rows_%s.jsonl" % name); p.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in rr), encoding="utf-8", newline="\n") if f else None
    p = p if f else Path("Matt/review/r1/rows_fixed.b8.jsonl"); sha = hashlib.sha256(p.read_bytes()).hexdigest(); sr = dict(test["since_read_rows"], rows_in_force_sha256=sha)
    print("%-28s %s" % (name, str((C.rows_since_read(m8, "Matt", test, sr, sha, p, runs))[0])[:230]))
go("as_it_is_now", False); go("proposed", True)
go("span_changed", True, lambda r: r["098"].update(span="Matt.15.10-Matt.15.12")); go("confidence_changed", True, lambda r: r["098"].update(confidence="low"))
go("evidence_refs_changed", True, lambda r: r["098"].update(boundary_evidence_refs=["x"])); go("unlisted_reason_changed", True, lambda r: r["001"].update(boundary_rationale="x"))
go("listed_reason_other_words", True, lambda r: r["098"].update(boundary_rationale="x"))
