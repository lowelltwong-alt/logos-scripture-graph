"""W2 lane: print for_fable_end_review items touching W2 verses (read-only)."""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
SPH = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb")
p = json.loads((SPH / "strategy_plan_Heb.json").read_text(encoding="utf-8"))
pat = re.compile(r"(?<![\d:])(?:3:\d+|4:(?:[1-9]|1[0-3]))(?![\d])")
for i, x in enumerate(p["for_fable_end_review"], 1):
    s = json.dumps(x, ensure_ascii=False)
    if pat.search(s):
        print(i, s)
print("cal rule:", p["cal_no_onset"]["rule"][:600])
