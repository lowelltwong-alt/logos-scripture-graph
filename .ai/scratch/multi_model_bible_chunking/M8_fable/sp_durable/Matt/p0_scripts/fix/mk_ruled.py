"""usage: mk_ruled.py RULING_CHECKED.json OUT.json FROM-TO ..."""
import hashlib, json, sys
from pathlib import Path
d = {"schema": "m8_matt_ruled_closures.v1", "closures_as_rows": [dict(zip(("from", "to"), x.split("-"))) for x in sys.argv[3:]],
     "ruled_by": "the judge between the two readers, matt_judge_a1#e1, claude-fable-5-2; ruling_checked.json sha256 " + hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest(),
     "ordered_by": "the coordinating session (local_f077ec81), 2026-12-21, under Lowell's yes of 2026-12-21T15:26:58Z to a judge for the places where the two readers differ",
     "replaces": "rule D1 of book_strategy_Matt.md at these places only; the plan itself is not edited, and D1 still holds at every closure not named here", "limit": "one judge's reading; the judge and one of the two readers are the same model"}
Path(sys.argv[2]).write_bytes((json.dumps(d, indent=1) + "\n").encode("utf-8")); print(sys.argv[2], len(d["closures_as_rows"]))
