"""The share of the one blind confirm lane K5. Part 1: the units the coordinating session named; part 2: the decisions a fixed script chose, in book order. It says nothing of why each was chosen.
usage: mk_k5_shares.py SP PICK.json UNITS(comma, 3-digit) OUT.json (create-only)"""
import hashlib, json, sys
from pathlib import Path
SP = Path(sys.argv[1]); P = json.load(open(sys.argv[2], encoding="utf-8")); M = SP / "Matt"; sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
order = [json.loads(l)["decision_id"] for l in (M / "review/r1/rows_fixed.b6.jsonl").read_text(encoding="utf-8").split("\n") if l.strip()]
want = {"M8-Matt-" + d for d in P["false_called"] + P["most_changed"]}; ents = {e["decision_id"] for e in json.loads((M / "disputes.json").read_text(encoding="utf-8"))["entries"]}; assert want <= ents, want - ents
dec = [d for d in order if d in want]; assert len(dec) == len(want); units = ["M8-Matt-" + u for u in sys.argv[3].split(",")]
json.dump({"schema": "m8_matt_record_check_shares.v1", "disputes_sha256": sha(M / "disputes.json"), "rows_sha256": sha(M / "review/r1/rows_fixed.b6.jsonl"), "words_sha256": sha(M / "decision_trail/greek_disagreements.v2.json"),
           "rule": "one lane, K5. Part 1: the units the coordinating session named. Part 2: decisions chosen by a fixed script, in book order.",
           "shares": {"K5": {"hard": dec, "sample": [], "words": [], "missing_search": False, "units": units}}}, open(sys.argv[4], "x", encoding="utf-8", newline="\n"), indent=1); print("part 2", len(dec), "| part 1", units)
