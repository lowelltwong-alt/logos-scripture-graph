"""More damaged examples for verify_find_acts_v2.py: commands saved in a variable, a function, and deliverables with a chosen number of steps. Usage: mk_test2.py TST_DIR"""
import json, sys
from pathlib import Path
D = Path(sys.argv[1])
P = 'python -B campaign/decision_index/show_decision.py --index Acts/decision_trail/index/decision_index_Acts.v1.jsonl '
def tr(name, *cmds):
    (D / name).write_text("".join(json.dumps({"message": {"role": "assistant", "model": "test", "content": [{"type": "tool_use", "name": "Bash", "input": {"command": c}}]}}) + "\n" for c in cmds), encoding="utf-8", newline="\n")
tr("u_saved4.jsonl", P + "--hardest 10 > a", P + "--unit M8-Acts-028 > b", 'O="C:/x"; S="' + P + '--unit M8-Acts-028"; $S --open > "$O/s3.txt" 2>&1; $S --trail > "$O/s4.txt" 2>&1; cat "$O/s3.txt"')
tr("u_saved3.jsonl", P + "--hardest 10 > a", 'S="' + P + '--unit M8-Acts-028"; $S > b; ${S} --open > c')
tr("u_single.jsonl", "S='" + P + "'; $S --hardest 5; $S --unit 1; $S --unit 2; $S --unit 3")
tr("u_func.jsonl", "f(){ " + P + '"$@"; }; f --hardest 5; f --unit 1; f --unit 2; f --unit 3')
g = json.loads((D / "good.json").read_text(encoding="utf-8"))
for n in (1, 2, 3, 4):
    g["steps"] = [{"n": i + 1, "command": "x", "told_me": "x"} for i in range(n)]
    (D / f"g{n}.json").write_text(json.dumps(g), encoding="utf-8", newline="\n")
