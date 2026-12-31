"""Print a line range (at most 120 lines) of a named pinned input, or a JSON key's value.
usage: python -B show.py ALIAS START END        (line range, 1-based inclusive)
       python -B show.py ALIAS key PATH.TO.KEY [maxchars]
"""
import sys, json
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
ALIAS = {
    "md": SP + r"\Acts\strategy_candidate\book_strategy_Acts.a1.md",
    "plan": SP + r"\Acts\strategy_candidate\strategy_plan_Acts.a1.json",
    "c2r": SP + r"\Acts\strategy_candidate\checks\c2_independent_reading.json",
    "val": SP + r"\Acts\_validate_strategy_acts.py",
    "lib": SP + r"\Acts\tools\acts_lib.py",
    "rom": SP + r"\Rom\strategy_candidate\a2_scripts\make_a2_rom.py",
    "dev": SP + r"\Acts\acts_device_inventory.json",
    "a2md": r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_A2_e2\book_strategy_Acts.a2.md",
}
sys.stdout.reconfigure(encoding="utf-8")
a = sys.argv[1]
p = ALIAS[a]
if sys.argv[2] == "key":
    d = json.load(open(p, encoding="utf-8"))
    for k in sys.argv[3].split("."):
        if k == "":
            continue
        d = d[int(k)] if isinstance(d, list) else d[k]
    mx = int(sys.argv[4]) if len(sys.argv) > 4 else 6000
    if isinstance(d, dict):
        print("KEYS:", list(d.keys()))
    s = json.dumps(d, ensure_ascii=False, indent=0)
    print(s[:mx])
else:
    s, e = int(sys.argv[2]), int(sys.argv[3])
    assert 0 < e - s + 1 <= 120, "at most 120 lines"
    lines = open(p, encoding="utf-8").read().split("\n")
    for i in range(s, min(e, len(lines)) + 1):
        print(f"{i}: {lines[i-1]}")
