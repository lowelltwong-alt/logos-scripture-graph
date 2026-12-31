"""RECORD-03 in the form the closing check 1194ab5fd5fe reads (sent_on): later_answer holds K4's later reason on M8-Matt-171 as a string, byte for byte as later_answer_K4.json has it; the file and
its digest move to later_answer_file and later_answer_sha256. Every other line of routed_items.addendum_2.jsonl stays byte for byte. usage: mk_record03_fix.py SP OUT.jsonl (create-only)"""
import hashlib, json, sys
from pathlib import Path
SP = Path(sys.argv[1]); M = SP / "Matt"; src = M / "fable_end_review/routed_items.addendum_2.jsonl"; L = src.read_text(encoding="utf-8").split("\n"); assert L[-1] == ""
la_p = M / "decision_trail/readers/K4/later_answer_K4.json"; la = json.loads(la_p.read_text(encoding="utf-8")); why = [a["why"] for a in la["answers"] if a["decision_id"] == "M8-Matt-171"]; assert len(why) == 1; why = why[0]
hit = [n for n, l in enumerate(L) if l and json.loads(l).get("id") == "RECORD-03"]; assert len(hit) == 1, hit; o = json.loads(L[hit[0]])
assert isinstance(o["later_answer"], dict) and o["later_answer"]["why"] == why and o["status"] == "open" and o["decision_ids"] == ["M8-Matt-171"]
assert o["later_answer"]["sha256"] == hashlib.sha256(la_p.read_bytes()).hexdigest()
n = {}
for k, v in o.items():
    if k == "later_answer": n["later_answer"] = why; n["later_answer_file"] = v["file"]; n["later_answer_sha256"] = v["sha256"]
    else: n[k] = v
L2 = L[:]; L2[hit[0]] = json.dumps(n, ensure_ascii=False)
assert [l for i, l in enumerate(L) if i != hit[0]] == [l for i, l in enumerate(L2) if i != hit[0]]
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write("\n".join(L2)); print("ok", hit[0] + 1, "of", len(L) - 1, "lines; later_answer chars", len(why))
