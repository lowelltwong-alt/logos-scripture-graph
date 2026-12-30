"""Run the installed closing check on Luke with a trial reader test from scratch in place of the installed one. Writes nothing.
usage (from SP): try_check.py TRIAL_TEST.json"""
import sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "campaign/decision_index")
import check_minimum_trail as C  # noqa: E402
trial, old = Path(sys.argv[1]), C.newest
C.newest = lambda d, pat: trial if pat.startswith("trail_reader_test") else old(d, pat)  # noqa: E731
bad, facts = C.check(Path("..").resolve(), "Luke", "sp_durable/Luke/close/rows_final.v6.jsonl", lean=True)
print(len(bad), "problems")
for b in bad: print(" -", str(b)[:330])
for k in ("graded_then_settled", "earlier_readers_on_record_only", "entry_and_story_marks", "changed_since_the_reader", "hardest_three"):
    if k in facts: print(k, ":", str(facts[k])[:300])
