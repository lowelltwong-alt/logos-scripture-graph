"""Print the parts of proof_results.json that decide the next step, compactly. usage: summ.py [keys,comma,separated]"""
import json, sys
from pathlib import Path

R = json.loads(Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_CK1\work\proof_results.json").read_text(encoding="utf-8"))
keys = sys.argv[1].split(",") if len(sys.argv) > 1 else list(R["steps"])
for k in keys:
    v = R["steps"].get(k)
    if isinstance(v, dict) and isinstance(v.get("out"), dict):
        o = v["out"]
        print(k, "rc", v.get("rc"), {x: o.get(x) for x in ("model", "agent_model", "pins", "brief_pin_check", "launch_message_check", "launch_message_gaps", "brief_sha256")})
    else:
        print(k, json.dumps(v, ensure_ascii=False)[:1800])
