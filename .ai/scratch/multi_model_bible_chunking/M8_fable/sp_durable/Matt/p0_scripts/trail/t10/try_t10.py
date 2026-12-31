"""python try_t10.py TRIAL.json WORKERS.jsonl [--rows-ok]   (from sp_durable) - the closing check with a trial reader test and worker list in place of the filed ones. Writes nothing.
--rows-ok: rows_since_read is taken as answered, so that everything behind it is checked too."""
import sys, time
sys.dont_write_bytecode = True; sys.path.insert(0, "campaign/decision_index"); sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
import check_minimum_trail as C
class Trial(type(Path())):
    """A trial file outside the campaign folder, named as if it were filed."""
    def relative_to(self, *a, **k): return Path("sp_durable/Matt/decision_trail") / self.name


t0 = time.time(); trial, work, old = Trial(Path(sys.argv[1]).resolve()), Trial(Path(sys.argv[2]).resolve()), C.newest
C.newest = lambda d, pat: trial if pat.startswith("trail_reader_test") else work if pat.startswith("worker_runs") else old(d, pat)
if "--edge" in sys.argv:       # a trial of the proposed rule: the reason in words (boundary_rationale) isn't an edge; every other field name is matched as before
    old_edge = C.EDGE_FIELD
    C.EDGE_FIELD = type("Edge", (), {"search": staticmethod(lambda k: None if k == "boundary_rationale" else old_edge.search(k))})
if "--rows-ok" in sys.argv: C.rows_since_read = lambda *a, **k: (None, "BYPASSED IN THIS TRIAL")
bad, facts = C.check(Path("..").resolve(), "Matt", "sp_durable/Matt/review/r1/rows_fixed.b8.jsonl", lean=True)
print(len(bad), "problems in %.0f s" % (time.time() - t0))
for b in bad: print(" -", str(b)[:900])
for k in ("graded_then_settled", "earlier_readers_on_record_only", "entry_and_story_marks", "changed_since_the_reader", "record_changed_after_the_read", "read_in_current_form", "changed_after_the_reader_read_it", "hardest_three", C.OW40): print("  .", k, ":", str(facts.get(k))[:420])
