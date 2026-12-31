"""More examples for verify_find_acts_v3.py: two variables whose names begin alike. Usage: test_verify_find_acts_v3.py TST_DIR"""
import json, sys
from pathlib import Path
D = Path(sys.argv[1]); H = 'SP="C:/m8/sp_durable"; S="$SP/campaign/decision_index/show_decision.py"; I="$SP/Acts/decision_trail/index/decision_index_Acts.v1.jsonl"; '
def tr(name, *cmds):
    (D / name).write_text("".join(json.dumps({"message": {"role": "assistant", "model": "test", "content": [{"type": "tool_use", "name": "Bash", "input": {"command": c}}]}}) + "\n" for c in cmds), encoding="utf-8", newline="\n")
R = 'python -B "$S" --index "$I" '
tr("w_two2.jsonl", H + R + "--hardest 10 > a; " + R + "--unit M8-Acts-028 > b")
tr("w_two4.jsonl", H + R + "--hardest 10 > a", H + R + "--unit M8-Acts-028 > b", H + R + "--unit M8-Acts-028 --trail > c; " + R + "--unit M8-Acts-028 --open > d; cat c")
tr("w_brace3.jsonl", H + 'python -B "${S}" --index "${I}" --hardest 10; python -B ${S} --index "$I" --unit M8-Acts-028; python -B "$S" --index "$I" --unit M8-Acts-028 --open')
