import json, sys
sys.dont_write_bytecode = True
from c1_common import *
bad = verify_all()
print("PIN_MISMATCH" if bad else "ALL_PINS_MATCH", len(P), bad)
fm = """# Lane C1 final message (EARLY WRITE, in progress)
- attempt acts_strategy_check_c1_a1, execution acts_strategy_check_c1_a1#e1; model claude-opus-5-5 (OW-25 grader_fallback, OW-48)
- verdict: PENDING (work in progress; this early file is not a passing final file)
- pins: %s
- I ran no listing and no glob.
""" % ("all %d match" % len(P) if not bad else "MISMATCH %r" % bad)
print("final_message sha", wout("final_message.md", fm))
md = rt("md").split("\n")
print("md lines", len(md), "bytes", len(rb("md")), "CR", rb("md").count(b"\r"))
for i, l in enumerate(md, 1):
    if l.startswith("#"):
        print(i, l[:110])
plan = rj("plan")
print("plan keys", list(plan.keys()) if isinstance(plan, dict) else type(plan))
for k, v in plan.items():
    if isinstance(v, list):
        print(" ", k, "list", len(v), (list(v[0].keys()) if v and isinstance(v[0], dict) else v[:3]))
    elif isinstance(v, dict):
        print(" ", k, "dict", list(v.keys())[:20])
    else:
        print(" ", k, repr(v)[:100])
